# ÉCLORA (core version)
Django backend + three.js frontend (no Node needed; internet needed for CDN, textures, Open-Meteo).

    cd backend
    python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py makemigrations core
    python manage.py migrate
    python manage.py seed
    python manage.py createsuperuser   # admin at /admin/
    python manage.py test core
    python manage.py runserver         # http://127.0.0.1:8000

No API keys. PostgreSQL: set PGDATABASE, PGUSER, PGPASSWORD, PGHOST, PGPORT (else SQLite).
Render: build `pip install -r requirements.txt && python manage.py makemigrations core && python manage.py migrate && python manage.py seed`,
start `gunicorn config.wsgi`, set DEBUG=0, SECRET_KEY, ALLOWED_HOSTS. Admin CSS needs a static server (e.g. WhiteNoise).

## Not included yet
React/TypeScript, DRF, Vercel config, live news feed, Orbit Explorer, astronaut/satellite profiles,
images, moons/asteroids, planet comparison, cloud/weather layers, saved states in database.
Seed data is curated sample content; verify at the source links.
