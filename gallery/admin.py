from django.contrib import admin

from .models import Category, ChartExample, ChartType, ColorPalette


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order', 'name']


@admin.register(ChartType)
class ChartTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'library', 'order']
    list_filter = ['category', 'library']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['category', 'order', 'name']


@admin.register(ChartExample)
class ChartExampleAdmin(admin.ModelAdmin):
    list_display = ['title', 'chart_type', 'is_featured', 'is_cached', 'created_at']
    list_filter = ['chart_type__category', 'chart_type__library', 'is_featured']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description']
    date_hierarchy = 'created_at'
    actions = ['render_selected_charts', 'clear_cache']

    @admin.display(boolean=True, description='Cached')
    def is_cached(self, obj):
        return obj.is_rendered

    @admin.action(description='Render selected charts')
    def render_selected_charts(self, request, queryset):
        success = 0
        errors = 0
        for chart in queryset:
            try:
                chart.render_and_cache()
                success += 1
            except Exception:
                errors += 1
        self.message_user(request, f'Rendered {success} charts. Errors: {errors}')

    @admin.action(description='Clear cache for selected charts')
    def clear_cache(self, request, queryset):
        count = 0
        for chart in queryset:
            chart.delete_svg_files()
            chart.rendered_at = None
            chart.save(update_fields=['rendered_at'])
            count += 1
        self.message_user(request, f'Cleared cache for {count} charts.')


@admin.register(ColorPalette)
class ColorPaletteAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_default']
    list_filter = ['is_default']
