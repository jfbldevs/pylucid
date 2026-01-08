from django.conf import settings


def site_settings(request):
    """Add site settings to template context."""
    return {
        'SITE_URL': getattr(settings, 'SITE_URL', 'https://www.pylucid.com'),
    }
