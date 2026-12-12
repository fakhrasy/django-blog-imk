# Django Blog — Human-Computer Interaction Coursework

[![CI](https://github.com/fakhrasy/django-blog-imk/actions/workflows/ci.yml/badge.svg)](https://github.com/fakhrasy/django-blog-imk/actions/workflows/ci.yml)
A Django web application built for the Human-Computer Interaction
(Interaksi Manusia dan Komputer) course at Cyber University.


![Django blog preview — blog, roster, tests](docs/preview.svg)

## Features

- `blog` app with a student roster page (`/siswa/`) rendered from a Django template
- Clean URL routing with Django admin enabled
- SQLite for local development

## Tech Stack

Python, Django, HTML/CSS

## Run Locally

```bash
pip install -r requirements.txt
export DJANGO_SECRET_KEY="your-own-secret"
export DJANGO_DEBUG=True
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/siswa/

## Highlights

- Student roster page rendered from a Django template at `/siswa/`
- Secret key and debug flag read from environment variables, nothing hard-coded
- Smoke tests cover rendering, template, title, and URL resolution
- CI runs compile check, `manage.py check`, and the test suite on every push

## Repository Structure

```
blog/                App: views, admin, templates, tests
  templates/siswa.html   Roster page template
  tests.py               Smoke tests
projekku/            Project settings, URLs, WSGI/ASGI
manage.py            Django entry point
requirements.txt     Django>=5.0
.github/workflows/ci.yml   CI pipeline
```

## Roadmap

- [ ] Move the roster from template markup into a model + admin editing
- [ ] Add a real blog post model with list and detail pages
- [ ] Style the roster with a CSS framework and responsive table

## Author

Fakhri Rasyid — Information Systems and Technology, Cyber University.
