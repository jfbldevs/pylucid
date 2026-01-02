"""
Migrate SVGs from database TextFields to static files.
Run this BEFORE applying the migration that removes the TextFields.
"""
import os

from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Migrate SVGs from database to static files'

    def handle(self, *args, **options):
        charts_dir = os.path.join(settings.STATIC_ROOT, 'charts')
        os.makedirs(charts_dir, exist_ok=True)

        # Use raw SQL to access the old fields that may still exist
        with connection.cursor() as cursor:
            cursor.execute('''
                SELECT slug, rendered_full, rendered_preview
                FROM gallery_chartexample
                WHERE rendered_full != '' AND rendered_full IS NOT NULL
            ''')
            rows = cursor.fetchall()

        if not rows:
            self.stdout.write(self.style.WARNING('No SVGs to migrate (fields may already be removed)'))
            return

        self.stdout.write(f'Migrating {len(rows)} SVGs to files...\n')

        success = 0
        for slug, rendered_full, rendered_preview in rows:
            try:
                # Save full SVG
                if rendered_full:
                    full_path = os.path.join(charts_dir, f'{slug}_full.svg')
                    with open(full_path, 'w', encoding='utf-8') as f:
                        f.write(rendered_full)

                # Save preview SVG
                if rendered_preview:
                    preview_path = os.path.join(charts_dir, f'{slug}_preview.svg')
                    with open(preview_path, 'w', encoding='utf-8') as f:
                        f.write(rendered_preview)

                self.stdout.write(f'  \u2713 {slug}')
                success += 1
            except Exception as e:
                self.stderr.write(self.style.ERROR(f'  \u2717 {slug}: {e}'))

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS(f'Migrated {success} SVGs to {charts_dir}'))
