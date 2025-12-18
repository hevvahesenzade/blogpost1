# Copilot/Agent instructions — Blogpostproject1

Quick, focused guidance so an AI coding agent is productive immediately.

## Big picture
- Django 4.0 monolith: project root `blogpost/` (settings, urls, wsgi) and a single app `posts/` that contains models, views, and admin customizations.
- Templates live in a top-level `templates/` folder (not inside `posts/`), static assets under `static_cdn/` and `static/` dev dirs, media files served from `media_cdn/`.
- DB: SQLite (`db.sqlite3`), migrations already present; ImageFields use Pillow (see `requirements.txt`).
- Tailwind CSS and Alpine.js are included via CDN in `templates/base.html` (no local tailwind build step present).

## Dev workflows & commands (exact)
- Setup: create/activate a venv, then: `pip install -r requirements.txt`.
- Migrations: `python manage.py makemigrations` (if changing models) and `python manage.py migrate`.
- Run local server: `python manage.py runserver` (media/static served automatically when DEBUG=True — see `blogpost/urls.py`).
- Admin: `python manage.py createsuperuser` to add posts/authors via admin (`posts/admin.py` registers models).
- Static collection (for deployment): `python manage.py collectstatic` (project uses `STATIC_ROOT = <BASE>/static_cdn`).

## Project-specific conventions & patterns
- Templates expect certain context names in views: some views use `object_list` (homepage/search), while other list views return `posts`/`category` (e.g., `postlist`). When editing templates or views, prefer matching the view-returned names.
- Models: key types to reference
  - `posts.models.Post` (fields: `title, slug, overview, timestamp, content, author, thumbnail, categories, featured`)
  - `posts.models.Category` (`title, subtitle, slug, thumbnail`)
  - `posts.models.Tag` (ordered by `-created_at`)
  - `posts.models.Author` links to `auth.User` via `OneToOneField` (create a User then Author row when adding authors programmatically).
- Templates often use Tailwind utility classes; the project uses the CDN-tailwind approach (`templates/base.html`).

## Important Gotchas & Examples (fix before automating work)
- URL/template/view mismatches are common and can break automated edits or tests. Notable examples:
  - `templates/post_list.html` expects `post.created_at`, `post.subtitle`, and a URL named `post_detail` (pk-based), but:
    - Model uses `timestamp` (not `created_at`)
    - `Post` model does not define `subtitle`
    - Project-level URLs use `path('post/<slug>/', post, name='post')` (slug-based), not `post_detail`.
  - `posts/urls.py` exists and defines `post_list` / `post_detail`, but the project `blogpost/urls.py` doesn't include `posts.urls` — it imports views directly. So `posts/urls.py` appears unused and out-of-sync.
  - `posts.views.tags_list` renders `'blog/tags_list.html'` but actual template is `templates/tags_list.html` (no `blog/` prefix).
- Recommendation: when changing templates or view signatures, always run the dev server and exercise affected pages; template name/URL name mismatches are frequent source of silent failures.

## Integration points
- Admin is primary authoring surface; no API endpoints or JS front-end bundling are present.
- Static and media files are served by Django in DEBUG (see `blogpost/urls.py`), so be mindful of production vs debug behavior.

## Tests & CI
- There are no meaningful tests in the repo (`posts/tests.py` is empty). Add focused, small tests for view→template context mapping if you change naming conventions.
- No CI config detected — make no assumptions about automated test runs or linters.

## When making changes, follow this checklist
1. Update `models.py` → create migrations → `migrate`.
2. Update template variables and URL names together: change either the view (context) or the template to match; confirm by running `runserver` and opening the page.
3. If adding images, ensure `MEDIA_ROOT`/`MEDIA_URL` are respected and Pillow is in `requirements.txt`.
4. If adding new routes, prefer editing `blogpost/urls.py` or add a clear `include('posts.urls')` and keep `posts/urls.py` in sync.
5. Run `collectstatic` when preparing a deployment (project uses `STATIC_ROOT = static_cdn`).

## Files to inspect for context/examples
- `blogpost/settings.py` — static/media config, installed apps.
- `blogpost/urls.py` — canonical URL routing used by the project.
- `posts/views.py` — actual view functions and expected context names.
- `posts/models.py` — canonical schema for Post/Category/Tag/Author.
- `templates/*.html` — templates frequently contain variable/URL name mismatches.
- `posts/admin.py` — how models are exposed in admin (useful when adding content).

---
If you'd like, I can: (A) add short unit tests that assert view context keys and template availability for the pages that currently mismatch, or (B) propose a small refactor to align template variable names to the model/view names. Which should I do next?