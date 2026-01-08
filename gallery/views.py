import io

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from .models import Category, ChartExample, ChartType


def home(request):
    categories = Category.objects.prefetch_related('chart_types__examples')
    chart_types = ChartType.objects.select_related('category').prefetch_related('examples')

    # Honeycomb gallery - 14 per row x 6 rows = 84 charts (compact)
    showcase_charts = ChartExample.objects.select_related(
        'chart_type__category'
    ).filter(
        rendered_at__isnull=False  # Only rendered charts
    ).order_by('?')[:84]  # Random selection

    # Stats for home page
    total_charts = ChartExample.objects.count()
    total_chart_types = ChartType.objects.count()
    total_categories = Category.objects.count()

    return render(request, 'gallery/home.html', {
        'categories': categories,
        'chart_types': chart_types,
        'showcase_charts': showcase_charts,
        'total_charts': f"{total_charts:,}",
        'total_chart_types': total_chart_types,
        'total_categories': total_categories,
    })


def gallery_list(request):
    categories = Category.objects.prefetch_related('chart_types').order_by('order', 'name')
    library_filter = request.GET.get('library', '')

    chart_types = ChartType.objects.select_related('category').order_by('category__order', 'category__name', 'order', 'name')
    if library_filter:
        chart_types = chart_types.filter(library=library_filter)

    return render(request, 'gallery/gallery_list.html', {
        'categories': categories,
        'chart_types': chart_types,
        'library_filter': library_filter,
    })


def category_detail(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    chart_types = category.chart_types.prefetch_related('examples')
    return render(request, 'gallery/category_detail.html', {
        'category': category,
        'chart_types': chart_types,
    })


def chart_type_detail(request, slug):
    """Show all examples for a specific chart type."""
    chart_type = get_object_or_404(
        ChartType.objects.select_related('category'),
        slug=slug
    )
    examples = chart_type.examples.all()
    return render(request, 'gallery/chart_type_detail.html', {
        'chart_type': chart_type,
        'examples': examples,
    })


def chart_detail(request, slug):
    chart = get_object_or_404(
        ChartExample.objects.select_related('chart_type__category'),
        slug=slug
    )

    # Highlight code (CSS loaded from static pygments.css)
    formatter = HtmlFormatter(style='monokai', linenos=False, cssclass='highlight')
    highlighted_code = highlight(chart.code, PythonLexer(), formatter)

    # Render chart if not cached
    if not chart.is_rendered:
        chart.render_and_cache()

    # For matplotlib: use static file URL
    # For plotly: read HTML content from file (interactive)
    if chart.chart_type.library == 'matplotlib':
        chart_html = f'<img src="{chart.svg_full_url}" class="w-full h-auto rounded-lg" alt="{chart.title}">'
    else:
        # Plotly: read HTML from file
        with open(chart.svg_full_path, 'r', encoding='utf-8') as f:
            chart_html = f.read()

    # Related charts
    related_charts = ChartExample.objects.filter(
        chart_type=chart.chart_type
    ).exclude(pk=chart.pk)[:4]

    return render(request, 'gallery/chart_detail.html', {
        'chart': chart,
        'highlighted_code': highlighted_code,
        'chart_html': chart_html,
        'related_charts': related_charts,
    })


def chart_preview(request, pk):
    """HTMX endpoint for chart preview in gallery grid."""
    chart = get_object_or_404(ChartExample, pk=pk)

    # Render if not cached
    if not chart.is_rendered:
        chart.render_and_cache()

    # Return img tag - use classes that work in flex containers
    html = f'<img src="{chart.svg_preview_url}" class="w-full h-full object-cover" alt="{chart.title}">'

    return HttpResponse(html)


def filter_charts(request):
    """HTMX endpoint for filtering charts."""
    library = request.GET.get('library', '')
    category_id = request.GET.get('category', '')

    charts = ChartExample.objects.select_related('chart_type__category')

    if library:
        charts = charts.filter(chart_type__library=library)
    if category_id:
        charts = charts.filter(chart_type__category_id=category_id)

    return render(request, 'gallery/partials/chart_grid.html', {
        'charts': charts[:12],
    })


def generate_chart(chart_example, preview=False):
    """Execute chart code and return HTML representation."""
    library = chart_example.chart_type.library
    code = chart_example.code

    # Safe namespace for execution
    namespace = {}

    try:
        if library == 'matplotlib':
            return _generate_matplotlib(code, namespace, preview)
        elif library == 'plotly':
            return _generate_plotly(code, namespace, preview)
    except Exception as e:
        return f'<div class="text-red-500 p-4">Error generating chart: {str(e)}</div>'

    return '<div class="text-gray-500 p-4">Unsupported library</div>'


def _generate_matplotlib(code, namespace, preview=False):
    """Generate matplotlib chart and return as SVG."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np

    # Clear all existing figures to ensure clean state between renders
    plt.close('all')

    # Provide imports in namespace
    namespace['plt'] = plt
    namespace['np'] = np

    # Modify code for preview (smaller size)
    if preview:
        import re
        code = re.sub(r'figsize=\(\d+,\s*\d+\)', 'figsize=(8, 5)', code)

    # Remove plt.show() as we'll save to buffer instead
    code = code.replace('plt.show()', '')

    # Execute complete code
    exec(code, namespace)

    # Get figure from namespace - check for seaborn FacetGrid first
    fig = None

    # Check for seaborn FacetGrid (g.fig) - common in lmplot, pairplot, etc.
    if 'g' in namespace and hasattr(namespace['g'], 'fig'):
        fig = namespace['g'].fig
    # Check for explicit fig variable
    elif 'fig' in namespace:
        fig = namespace['fig']
    # Fallback to current figure
    else:
        fig = plt.gcf()

    # Save to buffer as SVG
    buffer = io.BytesIO()
    fig.savefig(buffer, format='svg', bbox_inches='tight', pad_inches=0.2,
                facecolor=fig.get_facecolor(), edgecolor='none')
    buffer.seek(0)
    svg_content = buffer.getvalue().decode('utf-8')
    plt.close(fig)

    # Remove fixed width/height attributes from SVG root element only (for responsive scaling)
    # Be careful not to remove width/height from other elements like clipPath rects
    import re
    svg_content = re.sub(
        r'(<svg[^>]*)\s+width="[^"]*"',
        r'\1',
        svg_content,
        count=1  # Only first match (the root svg element)
    )
    svg_content = re.sub(
        r'(<svg[^>]*)\s+height="[^"]*"',
        r'\1',
        svg_content,
        count=1  # Only first match (the root svg element)
    )

    return svg_content


def _generate_plotly(code, namespace, preview=False):
    """Generate plotly chart. Returns SVG for preview, HTML for full view."""
    import plotly.graph_objects as go
    import plotly.express as px
    import numpy as np

    namespace['go'] = go
    namespace['px'] = px
    namespace['np'] = np

    # Execute code
    exec(code, namespace)

    # Get figure from namespace
    fig = namespace.get('fig')
    if fig is None:
        return '<div class="text-gray-500 p-4">No figure generated</div>'

    if preview:
        # For previews: generate static SVG (works with HTMX, no JS needed)
        fig.update_layout(
            width=400,
            height=280,
            margin=dict(l=50, r=30, t=50, b=40),
        )
        svg_bytes = fig.to_image(format='svg')
        svg_str = svg_bytes.decode('utf-8')
        # Make SVG responsive - remove fixed dimensions and add viewBox-based scaling
        import re
        # Remove width/height attributes and add responsive styling
        svg_str = re.sub(r'(<svg[^>]*)\s+width="[^"]*"', r'\1', svg_str)
        svg_str = re.sub(r'(<svg[^>]*)\s+height="[^"]*"', r'\1', svg_str)
        svg_str = re.sub(r'(<svg[^>]*)\s+style="[^"]*"', r'\1', svg_str)
        svg_str = svg_str.replace('<svg ', '<svg style="width:100%;height:100%;max-width:100%;" ')
        return svg_str
    else:
        # For full view: generate interactive HTML
        current_layout = fig.layout
        fig.update_layout(
            height=480,
            autosize=True,
        )

        # Set default margins only if not defined in chart code
        if not current_layout.margin.l and not current_layout.margin.t:
            fig.update_layout(margin=dict(l=60, r=40, t=80, b=60))

        return fig.to_html(
            full_html=False,
            include_plotlyjs='cdn',
            config={
                'responsive': True,
                'displayModeBar': True,
                'displaylogo': False,
                'scrollZoom': True,
                'doubleClick': 'reset',
                'linkText': '',
                'showLink': False,
                'plotlyServerURL': '',
                'toImageButtonOptions': {'filename': 'chart'},
                'modeBarButtonsToRemove': ['sendDataToCloud', 'editInChartStudio', 'lasso2d', 'select2d', 'hoverCompareCartesian'],
            }
        )


# Policy pages
def privacy_policy(request):
    return render(request, 'gallery/privacy_policy.html')


def terms_of_service(request):
    return render(request, 'gallery/terms_of_service.html')


def cookie_policy(request):
    return render(request, 'gallery/cookie_policy.html')


def about(request):
    from .models import ChartExample
    total_charts = ChartExample.objects.count()
    return render(request, 'gallery/about.html', {
        'total_charts': f"{total_charts:,}",
    })


def contact(request):
    from django.contrib import messages
    from .models import ContactMessage

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        message_text = request.POST.get('message', '').strip()

        if email and message_text:
            ContactMessage.objects.create(email=email, message=message_text)
            messages.success(request, 'Thanks for your message! We\'ll get back to you soon.')
        else:
            messages.error(request, 'Please fill in all fields.')

    return render(request, 'gallery/contact.html')
