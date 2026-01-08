from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import TemplateView

from gallery.sitemaps import (
    CategorySitemap,
    ChartExampleSitemap,
    ChartTypeSitemap,
    StaticViewSitemap,
)

sitemaps = {
    'static': StaticViewSitemap,
    'categories': CategorySitemap,
    'chart_types': ChartTypeSitemap,
    'charts': ChartExampleSitemap,
}

urlpatterns = [
    path('jfbl_admin/', admin.site.urls),
    path('', include('gallery.urls')),

    # SEO: Sitemap
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),

    # SEO: robots.txt (served from static in production, this is for dev)
    path('robots.txt', TemplateView.as_view(
        template_name='robots.txt',
        content_type='text/plain'
    ), name='robots_txt'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
