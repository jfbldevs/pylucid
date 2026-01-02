from django.core.management.base import BaseCommand

from gallery.models import ChartExample


class Command(BaseCommand):
    help = 'Pre-render all charts and save to static SVG files'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force re-render even if cache exists',
        )

    def handle(self, *args, **options):
        force = options['force']
        charts = ChartExample.objects.select_related('chart_type')

        if not force:
            # Only render charts without cache (rendered_at is None)
            charts = charts.filter(rendered_at__isnull=True)

        total = charts.count()

        if total == 0:
            self.stdout.write(self.style.SUCCESS('All charts already rendered!'))
            return

        self.stdout.write(f'Rendering {total} charts to static files...\n')

        success = 0
        errors = 0

        for i, chart in enumerate(charts, 1):
            try:
                chart.render_and_cache()
                self.stdout.write(
                    f'[{i}/{total}] \u2713 {chart.title} ({chart.chart_type.library})'
                )
                success += 1
            except Exception as e:
                self.stderr.write(
                    self.style.ERROR(f'[{i}/{total}] \u2717 {chart.title}: {e}')
                )
                errors += 1

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS(f'Rendered: {success}'))
        if errors:
            self.stdout.write(self.style.ERROR(f'Errors: {errors}'))
