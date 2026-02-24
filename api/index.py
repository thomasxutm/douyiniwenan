"""
Vercel entrypoint for FastAPI application
"""
from web.app import app

# Vercel looks for this 'app' variable
app = app
