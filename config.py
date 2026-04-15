"""
Configuration module for AI Debate Bot
Contains settings for the Flask application
"""

import os
from datetime import timedelta

# Environment
ENV = os.getenv('FLASK_ENV', 'development')
DEBUG = os.getenv('FLASK_DEBUG', True)

# Server
HOST = os.getenv('FLASK_HOST', '0.0.0.0')
PORT = int(os.getenv('FLASK_PORT', 5000))

# Session
PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
SESSION_TYPE = 'filesystem'
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

# Debate Settings
MAX_DEBATE_ROUNDS = 5
MIN_TOPIC_LENGTH = 3
MAX_TOPIC_LENGTH = 200
MIN_ARGUMENT_LENGTH = 3
MAX_ARGUMENT_LENGTH = 1000

# API Settings
JSON_SORT_KEYS = False
JSONIFY_PRETTYPRINT_REGULAR = True

# Security
SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
