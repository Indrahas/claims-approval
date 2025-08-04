
#!/usr/bin/env bash
set -euo pipefail
python manage.py migrate --noinput || true
python manage.py runserver 0.0.0.0:8000
