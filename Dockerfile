FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY requirements.txt requirements-render.txt ./
RUN pip install -r requirements-render.txt
COPY . .
RUN useradd --create-home --uid 10001 appuser \
    && mkdir -p /app/instance \
    && chown -R appuser:appuser /app
USER appuser
EXPOSE 10000
CMD ["gunicorn", "--config", "gunicorn.conf.py", "wsgi:app"]

