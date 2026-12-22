"""
ASGI config for mark_mcefra project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mark_mcefra.settings')

application = get_asgi_application()
