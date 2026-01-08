import os

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Lucide icon name")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ChartType(models.Model):
    LIBRARY_CHOICES = [
        ('matplotlib', 'Matplotlib'),
        ('plotly', 'Plotly'),
    ]

    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='chart_types'
    )
    library = models.CharField(max_length=20, choices=LIBRARY_CHOICES)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        unique_together = ['name', 'library']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.name}-{self.library}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.library})"


class ChartExample(models.Model):
    CHARTS_DIR = 'charts'

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    chart_type = models.ForeignKey(
        ChartType,
        on_delete=models.CASCADE,
        related_name='examples'
    )
    description = models.TextField(blank=True)
    code = models.TextField(help_text="Python code to generate the chart")
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Timestamp for when SVG files were last rendered
    rendered_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']

    @property
    def charts_base_path(self):
        """Base path for charts - uses first STATICFILES_DIRS in dev, STATIC_ROOT in prod."""
        if settings.DEBUG and settings.STATICFILES_DIRS:
            return os.path.join(settings.STATICFILES_DIRS[0], self.CHARTS_DIR)
        return os.path.join(settings.STATIC_ROOT, self.CHARTS_DIR)

    @property
    def svg_full_path(self):
        """Absolute filesystem path for full SVG."""
        return os.path.join(self.charts_base_path, f'{self.slug}_full.svg')

    @property
    def svg_preview_path(self):
        """Absolute filesystem path for preview SVG."""
        return os.path.join(self.charts_base_path, f'{self.slug}_preview.svg')

    @property
    def svg_full_url(self):
        """Static URL for full SVG with cache-busting."""
        base = f'{settings.STATIC_URL}{self.CHARTS_DIR}/{self.slug}_full.svg'
        if self.rendered_at:
            return f'{base}?v={int(self.rendered_at.timestamp())}'
        return base

    @property
    def svg_preview_url(self):
        """Static URL for preview SVG with cache-busting."""
        base = f'{settings.STATIC_URL}{self.CHARTS_DIR}/{self.slug}_preview.svg'
        if self.rendered_at:
            return f'{base}?v={int(self.rendered_at.timestamp())}'
        return base

    @property
    def is_rendered(self):
        """Check if SVG files exist."""
        return self.rendered_at is not None and os.path.exists(self.svg_full_path)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        # Invalidate cache if code changed
        if self.pk:
            old = ChartExample.objects.filter(pk=self.pk).values('code').first()
            if old and old['code'] != self.code:
                self.delete_svg_files()
                self.rendered_at = None

        super().save(*args, **kwargs)

    def delete_svg_files(self):
        """Delete existing SVG files."""
        for path in [self.svg_full_path, self.svg_preview_path]:
            if os.path.exists(path):
                os.remove(path)

    def render_and_cache(self):
        """Pre-render chart and save to SVG files."""
        from gallery.views import generate_chart

        # Ensure directory exists
        os.makedirs(self.charts_base_path, exist_ok=True)

        # Generate and save full SVG
        full_content = generate_chart(self, preview=False)
        with open(self.svg_full_path, 'w', encoding='utf-8') as f:
            f.write(full_content)

        # Generate and save preview SVG
        preview_content = generate_chart(self, preview=True)
        with open(self.svg_preview_path, 'w', encoding='utf-8') as f:
            f.write(preview_content)

        self.rendered_at = timezone.now()
        self.save(update_fields=['rendered_at'])

    def delete(self, *args, **kwargs):
        """Delete SVG files when model is deleted."""
        self.delete_svg_files()
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.title


class ColorPalette(models.Model):
    name = models.CharField(max_length=100)
    colors = models.JSONField(help_text="List of hex color codes")
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.email} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
