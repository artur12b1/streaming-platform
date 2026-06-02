#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate


python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='artur').exists():
    User.objects.create_superuser('artur', 'artur@gmail.com', 'Artur123@')
    print('Superuser created')
else:
  print('Superuser already exists')
"