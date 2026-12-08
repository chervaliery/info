# info

Tiny Flask **request-echo / connection-debug** service. Every request — any
method, any path — is dumped server-side and the client just gets a plain `Ok`.

Handy for inspecting what a client, proxy, or webhook actually sends: headers,
query args, form fields, uploaded files (base64-encoded), raw body, method and
remote IP.

## Behaviour

| Request | Response |
|---|---|
| any method, any path | `Ok` (200) — the full request is logged to stdout |

The request dump is printed to **stdout** (captured by the container log
pipeline), so watch the logs to see the details.

## Run locally

```bash
pip install -r requirements.txt
python3 info.py           # Flask dev server on http://0.0.0.0:5000
# or: gunicorn info:app
```

## Container

```bash
docker build -t info .
docker run --rm -p 127.0.0.1:9002:8000 info
```

Served by gunicorn (`info:app`) on :8000; Apache reverse-proxies the public
vhost to `127.0.0.1:9002`. Deployment is managed by Ansible
(see the migration repo).

## Files

- `info.py` — the Flask app (object `app`)
- `info.wsgi` — legacy mod_wsgi entrypoint (superseded by gunicorn)
- `Dockerfile`, `requirements.txt`, `.dockerignore` — container build
