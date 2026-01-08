"""
Generate Open Graph image for social media previews.
Run: python scripts/generate_og_image.py
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from pathlib import Path

# Output path
OUTPUT_PATH = Path(__file__).parent.parent / 'static' / 'og-image.png'

# Colors from PyLucid palette
BACKGROUND = '#0a0a0f'
CYAN = '#27D3F5'
CORAL = '#F5276C'
MINT = '#27F5B0'
PURPLE = '#4927F5'
AMBER = '#F5B027'
WHITE = '#ffffff'
GRAY = '#64748b'

def create_og_image():
    # Create figure with exact dimensions for social media (1200x630)
    fig = plt.figure(figsize=(12, 6.3), facecolor=BACKGROUND, dpi=100)

    # Main axes for the entire figure
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(BACKGROUND)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.3)
    ax.axis('off')

    # Add subtle grid pattern in background
    for i in range(0, 13):
        ax.axvline(x=i, color='#1a1a2e', linewidth=0.5, alpha=0.5)
    for i in np.arange(0, 6.5, 0.5):
        ax.axhline(y=i, color='#1a1a2e', linewidth=0.5, alpha=0.5)

    # === DECORATIVE CHARTS ===

    # Bar chart (left side)
    bar_heights = [2.5, 3.8, 2.9, 4.2, 3.1]
    bar_colors = [CORAL, AMBER, CYAN, MINT, PURPLE]
    for i, (h, c) in enumerate(zip(bar_heights, bar_colors)):
        rect = mpatches.FancyBboxPatch(
            (0.8 + i * 0.7, 0.8), 0.5, h,
            boxstyle="round,pad=0.02,rounding_size=0.1",
            facecolor=c, edgecolor='none', alpha=0.9
        )
        ax.add_patch(rect)

    # Line chart (right side)
    x_line = np.linspace(7, 11.2, 50)
    y_line = 1.5 + np.sin(x_line * 1.5) * 0.8 + (x_line - 7) * 0.3

    # Glow effect
    ax.plot(x_line, y_line, color=CYAN, linewidth=8, alpha=0.3)
    ax.plot(x_line, y_line, color=CYAN, linewidth=3, alpha=0.9)

    # Second line
    y_line2 = 1.2 + np.cos(x_line * 1.2) * 0.6 + (x_line - 7) * 0.25
    ax.plot(x_line, y_line2, color=CORAL, linewidth=6, alpha=0.3)
    ax.plot(x_line, y_line2, color=CORAL, linewidth=2, alpha=0.9)

    # Scatter points
    scatter_x = [7.5, 8.3, 9.1, 9.8, 10.5]
    scatter_y = [1.8, 2.4, 2.1, 2.9, 3.2]
    ax.scatter(scatter_x, scatter_y, s=80, c=MINT, alpha=0.9, zorder=5)
    ax.scatter(scatter_x, scatter_y, s=200, c=MINT, alpha=0.2, zorder=4)

    # === BRANDING ===

    # Logo bars (simplified version of the SVG logo)
    logo_x = 4.5
    logo_y = 4.2
    logo_bars = [
        (0, 0.6, 1.4, 0.9),    # x_offset, y_offset, height, alpha
        (0.5, 0.3, 1.7, 0.7),
        (1.0, 0.9, 1.1, 0.5),
        (1.4, 0.45, 1.55, 0.3),
    ]
    for x_off, y_off, h, a in logo_bars:
        rect = mpatches.FancyBboxPatch(
            (logo_x + x_off, logo_y + y_off), 0.35, h,
            boxstyle="round,pad=0.02,rounding_size=0.05",
            facecolor=CYAN, edgecolor='none', alpha=a
        )
        ax.add_patch(rect)

    # Title "PyLucid"
    ax.text(4.5, 3.6, 'Py', fontsize=48, fontweight='bold', color=CYAN,
            fontfamily='sans-serif', ha='left', va='top')
    ax.text(5.45, 3.6, 'Lucid', fontsize=48, fontweight='bold', color=WHITE,
            fontfamily='sans-serif', ha='left', va='top')

    # Tagline
    ax.text(6, 2.7, 'Modern Python Data Visualization', fontsize=18,
            color=GRAY, fontfamily='sans-serif', ha='center', va='top')

    # URL at bottom
    ax.text(6, 0.4, 'www.pylucid.com', fontsize=12,
            color='#475569', fontfamily='sans-serif', ha='center', va='bottom')

    # === DECORATIVE ELEMENTS ===

    # Glowing orbs (subtle)
    circle1 = mpatches.Circle((1, 5.5), 1.5, facecolor=CORAL, alpha=0.08)
    circle2 = mpatches.Circle((11, 5), 1.2, facecolor=CYAN, alpha=0.08)
    circle3 = mpatches.Circle((10, 0.5), 1, facecolor=MINT, alpha=0.06)
    ax.add_patch(circle1)
    ax.add_patch(circle2)
    ax.add_patch(circle3)

    # Save
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_PATH, dpi=100, facecolor=BACKGROUND,
                edgecolor='none', bbox_inches='tight', pad_inches=0)
    plt.close(fig)

    print(f"Generated: {OUTPUT_PATH}")
    print(f"Size: {OUTPUT_PATH.stat().st_size / 1024:.1f} KB")


if __name__ == '__main__':
    create_og_image()
