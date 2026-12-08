# info — Flask request-echo / connection-debug app, served by gunicorn.
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY info.py __init__.py ./

RUN useradd --no-create-home --shell /usr/sbin/nologin --uid 10001 appuser
USER appuser

EXPOSE 8000
# info.py exposes the Flask app object `app`.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", \
     "--forwarded-allow-ips", "*", "--access-logfile", "-", "info:app"]
