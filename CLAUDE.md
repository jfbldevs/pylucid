# PyLucid - Project Context

## Overview

PyLucid is a SaaS gallery for modern Python data visualizations. The goal is to demonstrate that matplotlib and plotly can produce beautiful, modern charts that rival JavaScript libraries like D3.js and Chart.js.

**Stack:**
- Django 5.2.9
- TailwindCSS v4 (standalone via django-tailwind)
- HTMX 2.0.4
- Matplotlib 3.9+ / Plotly 5.24+
- Pygments (Monokai theme for code highlighting)
- SQLite (development) / PostgreSQL (production)

## Quick Start

```bash
# Activate virtual environment
source env_pylucid/bin/activate

# Run development server
python manage.py runserver

# Run tests
python manage.py test

# Django shell (for data operations)
python manage.py shell
```

## Project Structure

```
PyLucid/
├── config/              # Django project settings
│   ├── settings.py      # Main settings
│   ├── urls.py          # Root URL configuration
│   └── wsgi.py
├── gallery/             # Main app
│   ├── models.py        # Category, ChartType, ChartExample, ColorPalette
│   ├── views.py         # Views + chart generation logic
│   ├── urls.py          # URL routing
│   ├── admin.py         # Admin configuration
│   └── templates/gallery/
│       ├── home.html
│       ├── gallery_list.html
│       ├── category_detail.html
│       ├── chart_type_detail.html
│       ├── chart_detail.html
│       └── partials/
│           └── chart_grid.html
├── theme/               # TailwindCSS theme app
│   ├── templates/
│   │   └── base.html    # Base template with nav, footer, dark mode
│   └── static/
│       └── css/
│           ├── dist/styles.css  # Compiled Tailwind
│           └── pygments.css     # Syntax highlighting + code container styles
├── env_pylucid/         # Virtual environment
├── db.sqlite3           # Development database
├── requirements.txt
└── manage.py
```

## Data Model

```
Category (1) ──── (N) ChartType (1) ──── (N) ChartExample
```

### Category
Groups chart types by purpose (Basic Charts, Statistical, Time Series, etc.)
- `name`, `slug`, `description`, `icon`, `order`

### ChartType
Specific visualization type for a library (e.g., "Bar Chart" for matplotlib)
- `name`, `slug`, `category`, `library` (matplotlib|plotly), `description`, `order`
- Unique constraint: `(name, library)`

### ChartExample
Individual chart implementation with code
- `title`, `slug`, `chart_type`, `description`, `code`, `is_featured`, `created_at`

## Current Gallery Stats

- **5 Categories:** Basic Charts, Pairwise Data, Statistical, Time Series, Part-to-Whole
- **20 Chart Types:** See full list below
- **439+ Charts:** All with modern styling (dark and light themes)

### Chart Types by Category

| Category | Chart Type | Library | Examples |
|----------|------------|---------|----------|
| Basic Charts | Bar Chart | matplotlib | 35 |
| Basic Charts | Area Chart | matplotlib | 40 |
| Basic Charts | Histogram | matplotlib | 79 |
| Basic Charts | Stackplot | matplotlib | 30 |
| Pairwise Data | Scatter Plot | matplotlib | 22 |
| Pairwise Data | Line & Scatter | matplotlib | 52 |
| Pairwise Data | 2D Histogram | matplotlib | 20 |
| Pairwise Data | Contour Plot | matplotlib | 10 |
| Pairwise Data | Hexbin Plot | matplotlib | 10 |
| Statistical | Boxplot | matplotlib | 40 |
| Statistical | Violin Plot | matplotlib | 40 |
| Time Series | Stairs Plot | matplotlib | 20 |
| Time Series | Stem Plot | matplotlib | 15 |
| Time Series | Event Plot | matplotlib | 20 |
| Part-to-Whole | Donut Chart | matplotlib | 1 |
| (+ Plotly variants) | | plotly | ~5 |

## Modern Design Style Guide

All charts must follow these principles:

### Visual Style
- **Dark backgrounds:** `#0a0a0f`, `#0d1117`, `#1a1a2e`
- **Light backgrounds:** `#ffffff` with `#1f2937` text
- **Glow effects:** Use `shadow` parameter or plot twice (thick alpha + thin solid)
- **No default styles:** Always customize facecolor, spine colors, tick colors, fonts

### CRITICAL: Theme Distribution Rule
**When creating multiple charts, ALWAYS alternate between dark and light themes (50/50 split).**

- If creating 20 charts: 10 dark theme + 10 light theme
- If creating 10 charts: 5 dark theme + 5 light theme
- If creating an odd number (e.g., 15): 8 dark + 7 light (or 7 dark + 8 light)

**Dark theme settings:**
```python
fig, ax = plt.subplots(figsize=(10, 6), facecolor='#0a0a0f')
ax.set_facecolor('#0a0a0f')
ax.tick_params(colors='#888888')
ax.set_xlabel('Label', color='white')
ax.set_title('Title', color='white')
for spine in ax.spines.values():
    spine.set_color('#333333')
```

**Light theme settings:**
```python
fig, ax = plt.subplots(figsize=(10, 6), facecolor='#ffffff')
ax.set_facecolor('#ffffff')
ax.tick_params(colors='#374151')
ax.set_xlabel('Label', color='#1f2937')
ax.set_title('Title', color='#1f2937')
for spine in ax.spines.values():
    spine.set_color('#e5e7eb')
ax.yaxis.grid(True, color='#f3f4f6', linewidth=0.5)
```

**Both themes use the same neon color palette for data visualization.**

### CRITICAL: Custom Colormaps Only
**NEVER use default matplotlib colormaps** like `viridis`, `plasma`, `RdYlGn`, `Blues`, `Greens`, `hot`, `coolwarm`, etc.
**NEVER use default matplotlib colors** like `C0`, `C1`, `tab:blue`, `tab:orange`, etc.

**ALWAYS create custom colormaps** using `LinearSegmentedColormap.from_list()` with the modern neon palette.

### Modern Neon Color Palette (PRIMARY - USE THESE)
```python
# Primary neon colors - USE THESE for all charts
NEON_PALETTE = {
    'coral': '#F5276C',
    'orange': '#F54927',
    'amber': '#F5B027',
    'cyan': '#27D3F5',
    'mint': '#27F5B0',
    'lime': '#6CF527',
    'purple': '#4927F5',
    'blue': '#276CF5',
    'yellow_lime': '#D3F527',
    'dark_red': '#9C2007',
    'red': '#C82909',
    'yellow': '#F5D327',
    'pink': '#F527B0',
    'deep_purple': '#5314E6',
    'dark': '#020B14',
}

# All colors as list for easy access
NEON_COLORS = [
    '#F5276C', '#F54927', '#F5B027', '#27D3F5', '#27F5B0',
    '#6CF527', '#4927F5', '#276CF5', '#D3F527', '#9C2007',
    '#C82909', '#F5D327', '#F527B0', '#5314E6', '#020B14'
]
```

### Example Gradient Combinations
```python
from matplotlib.colors import LinearSegmentedColormap

# Warm gradients
coral_to_amber = ['#F5276C', '#F54927', '#F5B027']
fire_gradient = ['#9C2007', '#C82909', '#F54927', '#F5B027']

# Cool gradients
cyan_to_purple = ['#27D3F5', '#276CF5', '#4927F5']
mint_to_blue = ['#27F5B0', '#27D3F5', '#276CF5']

# Vibrant gradients
lime_to_cyan = ['#6CF527', '#27F5B0', '#27D3F5']
pink_to_purple = ['#F527B0', '#5314E6', '#4927F5']

# Multi-color gradients (use sparingly, not "payaso"/clownish)
rainbow_subtle = ['#276CF5', '#27D3F5', '#6CF527', '#F5D327', '#F5276C']

# Usage
cmap = LinearSegmentedColormap.from_list('custom', coral_to_amber, N=256)
```

### Legacy Palettes (still valid)
```python
# Dark theme palettes
cyan_magenta = ['#0a0a0f', '#1a1a3f', '#06b6d4', '#ec4899']
neon_green = ['#0a0a0f', '#0d2818', '#22c55e', '#4ade80']
purple_gold = ['#0a0a0f', '#2d1b4e', '#8b5cf6', '#f59e0b']

# Light theme palettes
light_blue = ['#ffffff', '#dbeafe', '#3b82f6', '#1e40af']
light_green = ['#ffffff', '#dcfce7', '#22c55e', '#15803d']
```

### Color Palette Reference

| Theme | Background | Primary | Secondary | Accent |
|-------|------------|---------|-----------|--------|
| Cyan Dark | `#0a0a0f` | `#06b6d4` | `#22d3ee` | `#67e8f9` |
| Magenta Dark | `#0a0a0f` | `#ec4899` | `#f472b6` | `#f9a8d4` |
| Green Dark | `#0a0a0f` | `#22c55e` | `#4ade80` | `#86efac` |
| Purple Dark | `#0a0a0f` | `#8b5cf6` | `#a78bfa` | `#c4b5fd` |
| Amber Dark | `#0a0a0f` | `#f59e0b` | `#fbbf24` | `#fcd34d` |
| Red Dark | `#0a0a0f` | `#ef4444` | `#f87171` | `#fca5a5` |
| Light Blue | `#ffffff` | `#3b82f6` | `#60a5fa` | `#93c5fd` |
| Light Green | `#ffffff` | `#22c55e` | `#4ade80` | `#86efac` |

### Semantic Colors by Domain
- **Finance:** Green (`#22c55e`) for gains, Red (`#ef4444`) for losses
- **Medical:** Teal (`#14b8a6`), Blue (`#0891b2`) for clinical
- **Science:** Purple (`#8b5cf6`), Cyan (`#06b6d4`) for data
- **Cybersecurity:** Matrix green (`#22c55e`), Neon (`#4ade80`)
- **Energy:** Yellow (`#fbbf24`), Orange (`#f97316`)
- **Climate:** Blue-Red diverging for temperature anomalies

### Code Requirements
- **Complete & self-contained:** All imports included, copy-paste ready
- **Modern matplotlib patterns:** Use `fig, ax = plt.subplots()`, not `plt.figure()`
- **Consistent structure:**
  ```python
  import matplotlib.pyplot as plt
  import numpy as np

  # Data generation
  np.random.seed(42)

  # Figure setup with dark background
  fig, ax = plt.subplots(figsize=(10, 6), facecolor='#0a0a0a')
  ax.set_facecolor('#0a0a0a')

  # Custom colormap
  from matplotlib.colors import LinearSegmentedColormap
  colors = ['#0a0a0a', '#1a3a5f', '#4ecdc4', '#ffe66d']
  cmap = LinearSegmentedColormap.from_list('custom', colors, N=256)

  # Plot with styling
  # ...

  # Labels with white/light text
  ax.set_xlabel('X Label', fontsize=11, color='white', fontweight='500')
  ax.set_ylabel('Y Label', fontsize=11, color='white', fontweight='500')
  ax.set_title('Title', fontsize=14, color='white', fontweight='bold', pad=15)

  # Style spines and ticks
  ax.tick_params(colors='white', labelsize=9)
  for spine in ax.spines.values():
      spine.set_color('#333333')

  plt.tight_layout()
  plt.show()
  ```

### Domain-Specific Themes
Charts should represent state-of-the-art problems in their respective domains:
- **Finance:** Portfolio analysis, trading, risk metrics
- **Medicine:** Clinical trials, patient vitals, drug response
- **Science:** Particle physics, genomics, astronomy
- **Sports:** Player performance, game analytics
- **Climate:** Temperature anomalies, emissions, weather patterns
- **Cybersecurity:** Threat detection, network analysis
- **Manufacturing:** Quality control, production optimization

## URL Structure

| URL Pattern | View | Description |
|-------------|------|-------------|
| `/` | home | Homepage with featured charts |
| `/gallery/` | gallery_list | All chart types grid |
| `/gallery/<category_slug>/` | category_detail | Charts in category |
| `/chart-type/<slug>/` | chart_type_detail | All examples for a chart type |
| `/chart/<slug>/` | chart_detail | Single chart with code |
| `/htmx/chart-preview/<pk>/` | chart_preview | HTMX lazy-load preview |
| `/htmx/filter-charts/` | filter_charts | HTMX filter endpoint |

## Chart Generation

Charts are generated dynamically in `gallery/views.py`:

```python
def generate_chart(chart_example, preview=False):
    """Execute chart code and return HTML representation."""
    library = chart_example.chart_type.library

    if library == 'matplotlib':
        return _generate_matplotlib(code, namespace, preview)
    elif library == 'plotly':
        return _generate_plotly(code, namespace, preview)
```

- **Matplotlib:** Executes code, saves figure to base64 PNG
- **Plotly:** Executes code, returns `fig.to_html()` with CDN plotly.js
- **Preview mode:** Smaller dimensions for gallery grid thumbnails

## HTMX Integration

- `hx-boost="true"` on body for SPA-like navigation
- Lazy loading chart previews with `hx-trigger="intersect once"`
- Filter charts with `hx-get` and `hx-swap="innerHTML"`

**Important:** Styles in `{% block extra_css %}` don't persist during hx-boost navigation. All critical styles must be in static CSS files with `!important` for specificity.

## Known Issues & Solutions

### Code Zoom Issue (Fixed)
**Problem:** Code appeared zoomed on hx-boost navigation, correct only after refresh.
**Solution:** Moved styles from template `{% block extra_css %}` to `theme/static/css/pygments.css` with `!important` declarations and fixed `12px` font-size.

### Template Filter Display (Fixed)
**Problem:** `{{ examples.count|pluralize }}` showed raw in UI when split across lines.
**Solution:** Keep template tags on single line.

### F-string Errors in Chart Code
**Problem:** F-strings with newlines cause syntax errors.
**Solution:** Use `%` formatting or `.format()` for multi-line strings in chart code.

## Common Operations

### Create a New Chart Type
```python
from gallery.models import Category, ChartType

category = Category.objects.get(slug='statistical')
chart_type = ChartType.objects.create(
    name='New Chart',
    category=category,
    library='matplotlib',
    description='Description here'
)
```

### Create Chart Examples
```python
from gallery.models import ChartType, ChartExample

chart_type = ChartType.objects.get(slug='new-chart-matplotlib')
ChartExample.objects.create(
    title='Example Title',
    chart_type=chart_type,
    description='What this chart shows',
    code='''import matplotlib.pyplot as plt
import numpy as np
# ... complete code here
plt.show()'''
)
```

### Test Chart Rendering
```python
from gallery.models import ChartType, ChartExample
from gallery.views import generate_chart

chart = ChartExample.objects.get(slug='example-slug')
result = generate_chart(chart, preview=True)
if 'Error' in result:
    print(f"Failed: {result}")
else:
    print("Success!")
```

### Batch Test All Charts of a Type
```python
chart_type = ChartType.objects.get(slug='violin-plot')
for chart in chart_type.examples.all():
    result = generate_chart(chart, preview=True)
    status = "OK" if 'Error' not in result else "FAIL"
    print(f"{status}: {chart.title}")
```

## Development Workflow

1. **Create chart type** if it doesn't exist
2. **Create charts** in batches (10-20 at a time)
3. **Test rendering** for all new charts
4. **Verify in browser** at `/chart-type/<slug>/`

## Content Language

All chart titles, descriptions, and code comments must be in **English**.

## Files to Avoid Modifying

- `config/settings.py` - Only modify if adding new apps/middleware
- `gallery/migrations/` - Auto-generated, don't edit manually
- `theme/static/css/dist/styles.css` - Compiled output, edit source instead

## Files Frequently Modified

- `gallery/views.py` - Chart generation logic
- `gallery/models.py` - Data model (rarely)
- `theme/static/css/pygments.css` - Code highlighting styles
- `theme/templates/base.html` - Global layout
- `gallery/templates/gallery/*.html` - Page templates
