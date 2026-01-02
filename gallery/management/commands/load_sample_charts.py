from django.core.management.base import BaseCommand

from gallery.models import Category, ChartExample, ChartType, ColorPalette


class Command(BaseCommand):
    help = 'Load sample chart data for PyLucid gallery'

    def handle(self, *args, **options):
        self.stdout.write('Loading sample data...')

        # Create color palettes
        palettes = [
            {
                'name': 'Modern Gradient',
                'colors': ['#667eea', '#764ba2', '#f093fb', '#f5576c'],
                'is_default': True,
            },
            {
                'name': 'Ocean Breeze',
                'colors': ['#0077b6', '#00b4d8', '#90e0ef', '#caf0f8'],
            },
            {
                'name': 'Sunset Vibes',
                'colors': ['#ff6b6b', '#feca57', '#48dbfb', '#ff9ff3'],
            },
        ]

        for p in palettes:
            ColorPalette.objects.get_or_create(
                name=p['name'],
                defaults={'colors': p['colors'], 'is_default': p.get('is_default', False)}
            )

        # Create categories
        categories_data = [
            {'name': 'Basic Charts', 'icon': 'bar-chart-3', 'order': 1,
             'description': 'Fundamental visualization types for everyday data analysis'},
            {'name': 'Statistical', 'icon': 'scatter-chart', 'order': 2,
             'description': 'Charts for statistical analysis and distributions'},
            {'name': 'Time Series', 'icon': 'trending-up', 'order': 3,
             'description': 'Visualizations optimized for temporal data'},
            {'name': 'Part-to-Whole', 'icon': 'pie-chart', 'order': 4,
             'description': 'Show how parts contribute to the whole'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, _ = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'icon': cat_data['icon'],
                    'order': cat_data['order'],
                    'description': cat_data['description'],
                }
            )
            categories[cat_data['name']] = cat

        # Chart types and examples
        charts_data = [
            # Basic Charts - Matplotlib
            {
                'category': 'Basic Charts',
                'type_name': 'Bar Chart',
                'library': 'matplotlib',
                'description': 'Compare quantities across categories',
                'examples': [
                    {
                        'title': 'Modern Gradient Bar Chart',
                        'is_featured': True,
                        'description': 'A sleek bar chart with gradient colors and clean styling',
                        'code': '''# Modern color palette
colors = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#43e97b']

# Sample data
categories = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
values = [85, 72, 90, 65, 78]

# Create bars
bars = ax.bar(categories, values, color=colors, edgecolor='white', linewidth=1.5)

# Styling
ax.set_ylim(0, 100)
ax.set_ylabel('Performance Score', fontsize=11, fontweight='medium')
ax.set_title('Product Performance Comparison', fontsize=14, fontweight='bold', pad=15)

# Remove spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#e0e0e0')
ax.spines['bottom'].set_color('#e0e0e0')

# Grid
ax.yaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)

# Value labels
for bar, val in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
            f'{val}', ha='center', va='bottom', fontsize=10, fontweight='medium')

plt.tight_layout()''',
                    },
                    {
                        'title': 'Horizontal Bar Chart',
                        'description': 'Clean horizontal bars perfect for ranking data',
                        'code': '''# Data
categories = ['Engineering', 'Marketing', 'Sales', 'Design', 'Support']
values = [45, 38, 52, 28, 35]

# Color gradient
colors = ['#667eea', '#7c3aed', '#a855f7', '#c084fc', '#e9d5ff']

# Create horizontal bars
bars = ax.barh(categories, values, color=colors, edgecolor='white', height=0.6)

# Styling
ax.set_xlim(0, 60)
ax.set_xlabel('Team Size', fontsize=11)
ax.set_title('Department Headcount', fontsize=14, fontweight='bold', pad=15)

# Clean spines
for spine in ax.spines.values():
    spine.set_visible(False)

ax.xaxis.grid(True, linestyle='--', alpha=0.3)
ax.set_axisbelow(True)

# Value labels
for bar, val in zip(bars, values):
    ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
            f'{val}', va='center', fontsize=10)

plt.tight_layout()''',
                    },
                ],
            },
            # Basic Charts - Plotly
            {
                'category': 'Basic Charts',
                'type_name': 'Bar Chart',
                'library': 'plotly',
                'description': 'Interactive bar charts with hover effects',
                'examples': [
                    {
                        'title': 'Animated Bar Chart',
                        'is_featured': True,
                        'description': 'Interactive bar chart with smooth animations',
                        'code': '''import plotly.graph_objects as go

categories = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
values = [65, 72, 80, 85, 78, 92]

fig = go.Figure(data=[
    go.Bar(
        x=categories,
        y=values,
        marker=dict(
            color=values,
            colorscale=[[0, '#667eea'], [1, '#f093fb']],
            line=dict(width=0)
        ),
        text=values,
        textposition='outside',
        textfont=dict(size=12),
        hovertemplate='<b>%{x}</b><br>Value: %{y}<extra></extra>'
    )
])

fig.update_layout(
    title=dict(text='Monthly Performance', font=dict(size=18)),
    xaxis=dict(title='Month', showgrid=False),
    yaxis=dict(title='Score', showgrid=True, gridcolor='#f0f0f0'),
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(family='Inter, system-ui, sans-serif'),
)''',
                    },
                ],
            },
            # Line Charts
            {
                'category': 'Basic Charts',
                'type_name': 'Line Chart',
                'library': 'matplotlib',
                'description': 'Show trends over continuous data',
                'examples': [
                    {
                        'title': 'Multi-line Trend Chart',
                        'is_featured': True,
                        'description': 'Elegant multi-series line chart with area fill',
                        'code': '''# Data
x = np.linspace(0, 10, 50)
y1 = np.sin(x) * 30 + 50
y2 = np.cos(x) * 25 + 55
y3 = np.sin(x + 1) * 20 + 45

# Plot lines with fills
ax.plot(x, y1, color='#667eea', linewidth=2.5, label='Product A')
ax.fill_between(x, y1, alpha=0.1, color='#667eea')

ax.plot(x, y2, color='#f093fb', linewidth=2.5, label='Product B')
ax.fill_between(x, y2, alpha=0.1, color='#f093fb')

ax.plot(x, y3, color='#43e97b', linewidth=2.5, label='Product C')
ax.fill_between(x, y3, alpha=0.1, color='#43e97b')

# Styling
ax.set_xlabel('Time Period', fontsize=11)
ax.set_ylabel('Value', fontsize=11)
ax.set_title('Performance Trends', fontsize=14, fontweight='bold', pad=15)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#e0e0e0')
ax.spines['bottom'].set_color('#e0e0e0')

ax.legend(frameon=False, loc='upper right')
ax.yaxis.grid(True, linestyle='--', alpha=0.3)

plt.tight_layout()''',
                    },
                ],
            },
            # Plotly Line
            {
                'category': 'Basic Charts',
                'type_name': 'Line Chart',
                'library': 'plotly',
                'description': 'Interactive line visualizations',
                'examples': [
                    {
                        'title': 'Interactive Trend Lines',
                        'description': 'Smooth interactive line chart with hover details',
                        'code': '''import plotly.graph_objects as go

x = list(range(1, 13))
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=months, y=[30, 35, 40, 55, 65, 70, 75, 72, 68, 60, 50, 45],
    mode='lines+markers',
    name='2024',
    line=dict(color='#667eea', width=3),
    marker=dict(size=8),
    fill='tozeroy',
    fillcolor='rgba(102, 126, 234, 0.1)'
))

fig.add_trace(go.Scatter(
    x=months, y=[25, 30, 35, 45, 55, 60, 65, 68, 62, 55, 45, 40],
    mode='lines+markers',
    name='2023',
    line=dict(color='#f093fb', width=3),
    marker=dict(size=8),
))

fig.update_layout(
    title='Year over Year Comparison',
    xaxis_title='Month',
    yaxis_title='Revenue (M)',
    hovermode='x unified',
    plot_bgcolor='white',
    legend=dict(orientation='h', y=1.1),
)''',
                    },
                ],
            },
            # Statistical - Scatter
            {
                'category': 'Statistical',
                'type_name': 'Scatter Plot',
                'library': 'matplotlib',
                'description': 'Visualize relationships between variables',
                'examples': [
                    {
                        'title': 'Bubble Scatter Plot',
                        'is_featured': True,
                        'description': 'Modern scatter plot with size encoding',
                        'code': '''np.random.seed(42)

# Generate data
n = 50
x = np.random.randn(n) * 2 + 5
y = x * 0.8 + np.random.randn(n) * 1.5
sizes = np.random.randint(50, 400, n)
colors = np.random.rand(n)

# Create scatter
scatter = ax.scatter(x, y, s=sizes, c=colors, cmap='viridis',
                     alpha=0.6, edgecolors='white', linewidth=1.5)

# Styling
ax.set_xlabel('Feature X', fontsize=11)
ax.set_ylabel('Feature Y', fontsize=11)
ax.set_title('Correlation Analysis', fontsize=14, fontweight='bold', pad=15)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add trend line
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
ax.plot(x, p(x), '--', color='#f093fb', linewidth=2, alpha=0.8, label='Trend')

ax.legend(frameon=False)
plt.tight_layout()''',
                    },
                ],
            },
            # Part-to-Whole - Donut
            {
                'category': 'Part-to-Whole',
                'type_name': 'Donut Chart',
                'library': 'matplotlib',
                'description': 'Modern alternative to pie charts',
                'examples': [
                    {
                        'title': 'Modern Donut Chart',
                        'is_featured': True,
                        'description': 'Clean donut chart with center text',
                        'code': '''# Data
sizes = [35, 25, 20, 12, 8]
labels = ['Desktop', 'Mobile', 'Tablet', 'Smart TV', 'Other']
colors = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#43e97b']

# Create donut
wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors,
                                   autopct='%1.0f%%', pctdistance=0.75,
                                   wedgeprops=dict(width=0.5, edgecolor='white', linewidth=2),
                                   textprops=dict(fontsize=10))

# Style percentage text
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')

# Center text
ax.text(0, 0, 'Device\\nUsage', ha='center', va='center',
        fontsize=14, fontweight='bold', color='#374151')

ax.set_title('Traffic by Device', fontsize=14, fontweight='bold', pad=15)

plt.tight_layout()''',
                    },
                ],
            },
            # Plotly Donut
            {
                'category': 'Part-to-Whole',
                'type_name': 'Donut Chart',
                'library': 'plotly',
                'description': 'Interactive donut with animations',
                'examples': [
                    {
                        'title': 'Interactive Donut',
                        'description': 'Animated donut chart with hover effects',
                        'code': '''import plotly.graph_objects as go

labels = ['Chrome', 'Safari', 'Firefox', 'Edge', 'Other']
values = [65, 18, 8, 6, 3]
colors = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#43e97b']

fig = go.Figure(data=[go.Pie(
    labels=labels,
    values=values,
    hole=0.6,
    marker=dict(colors=colors, line=dict(color='white', width=2)),
    textinfo='percent',
    textposition='outside',
    textfont=dict(size=12),
    hovertemplate='<b>%{label}</b><br>%{value}%<br>Share: %{percent}<extra></extra>'
)])

fig.update_layout(
    title=dict(text='Browser Market Share', font=dict(size=18)),
    showlegend=True,
    legend=dict(orientation='h', y=-0.1),
    annotations=[dict(text='Browsers', x=0.5, y=0.5, font_size=16, showarrow=False)],
)''',
                    },
                ],
            },
            # Time Series - Area
            {
                'category': 'Time Series',
                'type_name': 'Area Chart',
                'library': 'plotly',
                'description': 'Stacked areas for cumulative data',
                'examples': [
                    {
                        'title': 'Stacked Area Chart',
                        'is_featured': True,
                        'description': 'Beautiful stacked area visualization',
                        'code': '''import plotly.graph_objects as go

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=months, y=[20, 25, 30, 35, 40, 45],
    mode='lines',
    name='Organic',
    stackgroup='one',
    line=dict(width=0.5, color='#667eea'),
    fillcolor='rgba(102, 126, 234, 0.7)'
))

fig.add_trace(go.Scatter(
    x=months, y=[15, 18, 22, 25, 28, 30],
    mode='lines',
    name='Paid',
    stackgroup='one',
    line=dict(width=0.5, color='#f093fb'),
    fillcolor='rgba(240, 147, 251, 0.7)'
))

fig.add_trace(go.Scatter(
    x=months, y=[10, 12, 15, 18, 20, 22],
    mode='lines',
    name='Direct',
    stackgroup='one',
    line=dict(width=0.5, color='#43e97b'),
    fillcolor='rgba(67, 233, 123, 0.7)'
))

fig.update_layout(
    title='Traffic Sources Over Time',
    xaxis_title='Month',
    yaxis_title='Visitors (K)',
    hovermode='x unified',
    plot_bgcolor='white',
)''',
                    },
                ],
            },
        ]

        # Create chart types and examples
        for chart_data in charts_data:
            category = categories[chart_data['category']]

            chart_type, _ = ChartType.objects.get_or_create(
                name=chart_data['type_name'],
                library=chart_data['library'],
                defaults={
                    'category': category,
                    'description': chart_data.get('description', ''),
                }
            )

            for example in chart_data['examples']:
                ChartExample.objects.get_or_create(
                    title=example['title'],
                    defaults={
                        'chart_type': chart_type,
                        'description': example.get('description', ''),
                        'code': example['code'],
                        'is_featured': example.get('is_featured', False),
                    }
                )

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
