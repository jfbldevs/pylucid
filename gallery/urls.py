from django.urls import path

from . import views

app_name = 'gallery'

urlpatterns = [
    path('', views.home, name='home'),
    path('gallery/', views.gallery_list, name='gallery_list'),
    path('gallery/<slug:category_slug>/', views.category_detail, name='category_detail'),
    path('chart-type/<slug:slug>/', views.chart_type_detail, name='chart_type_detail'),
    path('chart/<slug:slug>/', views.chart_detail, name='chart_detail'),
    # HTMX partials
    path('htmx/chart-preview/<int:pk>/', views.chart_preview, name='chart_preview'),
    path('htmx/filter-charts/', views.filter_charts, name='filter_charts'),
]
