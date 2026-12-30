"""
seed_prod: Idempotent production seeding for MAARK Institute.

Usage:
    python manage.py seed_prod --fixture db_dump.json [--force-load]

Behavior:
  1. Postgres-only guard (raises CommandError on any other vendor).
  2. Loads the fixture (auth.User + core models) only when all core
     models are empty OR --force-load is passed.
  3. Resets Postgres sequences (sqlsequencereset) so future admin
     creates don't collide with the loaded Pks.
  4. For each model with an image field, uploads the local media file
     to Cloudinary via the default storage backend (MediaCloudinaryStorage).
     Skips objects whose image URL already resolves to a live Cloudinary
     URL (idempotent re-runs are safe).
"""
import os
import re
import io
import urllib.request

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.core.files.base import ContentFile
from django.db import connection


# Model -> (model class attr, display name attr, image field, upload_to prefix)
MEDIA_MODELS = {
    'Coach': ('Coach', 'name', 'image', 'coach_images/'),
    'Event': ('Event', 'title', 'image', 'event_images/'),
    'SuccessStory': ('SuccessStory', 'student_name', 'image', 'success_images/'),
    'Infrastructure': ('Infrastructure', 'title', 'image', 'infrastructure_images/'),
}


def _mask_url(url: str) -> str:
    """Strip any userinfo (user:pass@) from a URL before printing."""
    if not url:
        return url
    return re.sub(r'(?<=://)([^/@]+@)', '***@', url)


class Command(BaseCommand):
    help = (
        'Seed the production database: load fixture, reset sequences, '
        'and upload local media files to Cloudinary.'
    )

    def add_arguments(self, parser):
        parser.add_argument(
            '--fixture',
            default='db_dump.json',
            help='Path to the JSON fixture (relative to BASE_DIR). Default: db_dump.json',
        )
        parser.add_argument(
            '--force-load',
            action='store_true',
            help='Force loaddata even if core models are not empty.',
        )

    def handle(self, *args, **options):
        # --- 1. Postgres guard -------------------------------------------------
        if connection.vendor != 'postgresql':
            raise CommandError(
                f"seed_prod only runs against Postgres. "
                f"Current DB vendor: {connection.vendor!r}"
            )

        # --- 2. Idempotent loaddata -------------------------------------------
        from apps.core.models import Coach, Event, SuccessStory, Infrastructure, JobNotification

        core_models = [Coach, Event, SuccessStory, Infrastructure, JobNotification]
        already_seeded = all(m.objects.count() == 0 for m in core_models)

        fixture_path = options['fixture']
        if not os.path.isabs(fixture_path):
            fixture_path = os.path.join(str(settings.BASE_DIR), fixture_path)
        if not os.path.exists(fixture_path):
            raise CommandError(f"Fixture not found: {fixture_path}")

        if not already_seeded and not options['force_load']:
            self.stdout.write(
                "DB already seeded, skipping loaddata (pass --force-load to override)."
            )
        else:
            self.stdout.write(f"Loading fixture: {os.path.basename(fixture_path)}")
            call_command('loaddata', fixture_path, verbosity=0, interactive=False)

        # --- 3. Reset Postgres sequences --------------------------------------
        # sqlsequencereset only PRINTS the SQL; we must execute it ourselves.
        self.stdout.write("Resetting Postgres sequences for core + auth ...")
        from django.core.management.commands.sqlsequencereset import Command as SeqCmd
        from io import StringIO

        buffer = StringIO()
        seq_cmd = SeqCmd()
        seq_cmd.execute('core', 'auth', stdout=buffer)
        sql_script = buffer.getvalue().strip()

        if sql_script:
            with connection.cursor() as cursor:
                # Split on standalone ';' followed by newline; execute each statement.
                statements = [s.strip() for s in sql_script.split(';') if s.strip()]
                for stmt in statements:
                    try:
                        cursor.execute(stmt)
                    except Exception:
                        # Some dialects emit SET statements that fail in a
                        # transaction block; ignore non-fatal errors.
                        pass
            connection.commit()
        self.stdout.write("Sequences reset.")

        # --- 4. Media upload loop --------------------------------------------
        results = []  # list of (model, obj_label, status, url_or_note)

        for model_key, (model_attr, name_attr, img_field, upload_to) in MEDIA_MODELS.items():
            model_cls = __import__('apps.core.models', fromlist=[model_attr])
            model_cls = getattr(model_cls, model_attr)

            for obj in model_cls.objects.all():
                label = str(getattr(obj, name_attr, obj))
                image_name = getattr(obj, img_field, None)

                if not image_name:
                    results.append((model_key, label, 'no image', ''))
                    continue

                # 4a. Idempotency: if image.url already points at a live
                #     Cloudinary URL, do a HEAD check and skip on 200.
                try:
                    existing_url = obj.image.url
                except Exception:
                    existing_url = None

                if existing_url and 'res.cloudinary.com' in existing_url:
                    try:
                        req = urllib.request.Request(existing_url, method='HEAD')
                        with urllib.request.urlopen(req, timeout=15) as resp:
                            code = resp.getcode()
                        if code == 200:
                            results.append(
                                (model_key, label, 'already live', _mask_url(existing_url))
                            )
                            continue
                    except Exception:
                        pass  # fall through to re-upload

                # 4b. Locate the local file.
                base_media = settings.BASE_DIR / 'media'
                local_path = base_media / image_name
                if not local_path.exists():
                    # Try the model's upload_to prefix with just the basename.
                    local_path = base_media / upload_to / os.path.basename(image_name)
                if not local_path.exists():
                    results.append((model_key, label, 'missing local file', str(image_name)))
                    continue

                # 4c. Upload through the default storage (Cloudinary in prod).
                with open(local_path, 'rb') as f:
                    content = f.read()
                stored_name = obj.image.save(
                    os.path.basename(local_path),
                    ContentFile(content),
                    save=True,
                )
                new_url = _mask_url(obj.image.url)
                results.append((model_key, label, 'uploaded', new_url))

        # --- 5. Summary table -------------------------------------------------
        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('Media upload summary:'))
        self.stdout.write('')
        header = f"{'Model':<16} {'Object':<40} {'Status':<16} URL"
        self.stdout.write(header)
        self.stdout.write('-' * len(header))
        for model_key, label, status, url in results:
            self.stdout.write(f"{model_key:<16} {label:<40} {status:<16} {url}")

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('seed_prod complete.'))
