from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Category, ChartExample, ChartType


class StaticViewSitemap(Sitemap):
    """Sitemap for static pages like home, about, contact, policies."""
    priority = 0.8
    changefreq = 'monthly'

    def items(self):
        return [
            'gallery:home',
            'gallery:gallery_list',
            'gallery:about',
            'gallery:contact',
            'gallery:privacy_policy',
            'gallery:terms_of_service',
            'gallery:cookie_policy',
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        if item == 'gallery:home':
            return 1.0
        elif item == 'gallery:gallery_list':
            return 0.9
        return 0.5


class ChartTypeSitemap(Sitemap):
    """Sitemap for chart type pages (e.g., Bar Chart, Line Chart)."""
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return ChartType.objects.all()

    def location(self, obj):
        return reverse('gallery:chart_type_detail', kwargs={'slug': obj.slug})

    def lastmod(self, obj):
        # Get the most recent example update for this chart type
        latest = obj.examples.order_by('-updated_at').first()
        return latest.updated_at if latest else None


class ChartExampleSitemap(Sitemap):
    """Sitemap for individual chart examples - the main content."""
    changefreq = 'weekly'
    priority = 0.9
    limit = 1000  # Split into chunks if > 1000 items

    def items(self):
        return ChartExample.objects.select_related('chart_type').order_by('-updated_at')

    def location(self, obj):
        return reverse('gallery:chart_detail', kwargs={'slug': obj.slug})

    def lastmod(self, obj):
        return obj.updated_at


class CategorySitemap(Sitemap):
    """Sitemap for category pages."""
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return Category.objects.all()

    def location(self, obj):
        return reverse('gallery:category_detail', kwargs={'category_slug': obj.slug})
