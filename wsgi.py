"""WSGI entry point; app data is stored in the local SQLite database."""
from app import create_app

app = create_app()

