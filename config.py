"""
Configuration file for Gmail API integration
"""

import os

# OAuth credentials file (recommended)
CREDENTIALS_FILE = 'credentials.json'

# OAuth scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Redirect URI (MUST MATCH CLOUD CONSOLE)
REDIRECT_URI = os.environ.get(
    'REDIRECT_URI',
    'http://localhost:5000/oauth2callback'
)

# Flask session secret
SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    os.urandom(24).hex()
)

# Gmail settings
MAX_EMAILS_TO_FETCH = 100

# Server settings
PORT = int(os.environ.get('PORT', 5000))
HOST = os.environ.get('HOST', '0.0.0.0')
