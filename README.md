# PyLucid

A gallery of modern Python data visualizations: about 2,000 matplotlib and plotly chart examples, each with its full source code. PyLucid set out to show that Python charts can look as polished as anything built with D3.js or Chart.js.

The gallery used to run at pylucid.com. The site is offline, but everything it showed is in this repository.

## What's inside

| Path | Contents |
| --- | --- |
| `gallery_data.json` | All gallery content as a Django fixture: 10 categories, 52 chart types, 2,018 chart examples with their source code, and 3 color palettes |
| `static/charts/` | A rendered SVG of every example (`<slug>_full.svg` and `<slug>_preview.svg`) |
| `CLAUDE.md` | The design guide behind the charts: color palettes, gradients, and the dark and light theme settings |
| `gallery/` | The Django app: models, views and templates |
| `theme/` | Base templates and the compiled Tailwind CSS |

To browse the chart code without running the site, open `gallery_data.json` and look at the `gallery.chartexample` entries: each has a `code` field with the complete script.

## The color palette

Every chart uses a custom neon palette instead of matplotlib's default colors and colormaps:

```python
NEON_COLORS = [
    '#F5276C', '#F54927', '#F5B027', '#27D3F5', '#27F5B0',
    '#6CF527', '#4927F5', '#276CF5', '#D3F527', '#9C2007',
    '#C82909', '#F5D327', '#F527B0', '#5314E6', '#020B14',
]
```

Gradients are built from it with `LinearSegmentedColormap`:

```python
from matplotlib.colors import LinearSegmentedColormap

cyan_to_purple = ['#27D3F5', '#276CF5', '#4927F5']
cmap = LinearSegmentedColormap.from_list('cyan_to_purple', cyan_to_purple, N=256)
```

Dark charts use a `#0a0a0f` background and light charts use `#ffffff`. See the "Modern Design Style Guide" section of `CLAUDE.md` for the full set of gradients and theme settings.

## Run the gallery locally

You need Python 3.11 or later.

```bash
git clone https://github.com/jfbldevs/pylucid.git
cd pylucid
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py loaddata gallery_data.json
python manage.py runserver
```

Then open http://localhost:8000.

The site uses SQLite and an in-memory cache by default, so it needs no database or Redis server. The compiled CSS is included, so Node.js is not needed either.

## Stack

Django 5, HTMX, Tailwind CSS, matplotlib, plotly and Pygments.

## License

[MIT](LICENSE). You are free to use the code and the charts in your own work, including commercial work.
