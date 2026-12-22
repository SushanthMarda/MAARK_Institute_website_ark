"""
WSGI config for mark_mcefra project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mark_mcefra.settings')

application = get_wsgi_application()
