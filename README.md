# Flask and MongoDB assignment

Python 3.11+ recommended.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
# Edit .env with your Atlas connection string
python app.py
```

Open http://127.0.0.1:5000. GET /api reads data/items.json on every request. POST / validates fields, inserts into MongoDB Atlas, and redirects with HTTP 303 to /success. Failed validation or database errors render the same form with retained values; credentials are never displayed.

Atlas setup: create a cluster, create a database user with readWrite permission for flask_assignment, allow your current client IP in Network Access, and copy the Drivers connection string into .env. URL-encode special characters in the database password. Never commit .env.

```sh
python -m pytest -q
curl -i http://127.0.0.1:5000/api
curl -i -d 'name=Test&email=test@example.com&message=Hello' http://127.0.0.1:5000/
```

## Verified behavior

A real form submission was inserted into MongoDB Atlas and read back. Browser screenshots cover the form, JSON API, success redirect, saved document and a same-page error (deliberately missing configuration). Unit tests separately cover a simulated database connection failure. See Assignment_Documentation.docx and screenshots/.

## GitHub

Publication pending explicit approval of included evidence. The URL below is planned and is not yet live.

https://github.com/veerbhadrasinh-8/Flask_and_MongoDB_Veerbhadrasinh_Jadeja

## Credentials

The ZIP and public repository deliberately exclude .env. Configure your own Atlas URI using .env.example. The database and collection are created automatically on the first successful insertion. No sample dataset is required.

## Optional production launch

Run `gunicorn --bind 127.0.0.1:8000 app:app` behind an HTTPS reverse proxy. Add rate limiting before public deployment.

## AI assistance

This project, tests and documentation were prepared with OpenAI Codex assistance. The Atlas account and GitHub login were configured by Veerbhadrasinh Jadeja. Automated verification checked the resulting application.
