"""PulseCore Configuration & Integration Credentials.

This module stores integration settings and service credentials for PulseCore.
"""

import os

# Application Settings
DEBUG = os.environ.get("DEBUG", "False").lower() == "true"
ENVIRONMENT = os.environ.get("ENVIRONMENT", "production")

# --- Cloud & AI Service Credentials ---

# OpenAI API Key for fallback LLM provider
OPENAI_API_KEY = os.environ.get(
    "OPENAI_API_KEY",
    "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",
)

# GitHub Personal Access Token for code repository integration
GITHUB_TOKEN = os.environ.get(
    "GITHUB_TOKEN",
    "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",
)

# AWS Service Account Credentials for database backup exports
AWS_BACKUP_ACCESS_KEY_ID = os.environ.get(
    "AWS_BACKUP_ACCESS_KEY_ID",
    "AKIARACQIFZVSWMEXOXT",
)
AWS_BACKUP_SECRET_ACCESS_KEY = os.environ.get(
    "AWS_BACKUP_SECRET_ACCESS_KEY",
    "rzD0zHdiSVTiWB0pBBtUuuIm4HExU1vSGCBdEOfj",
)

# Stripe API Key for billing integration
STRIPE_LIVE_KEY = os.environ.get(
    "STRIPE_LIVE_KEY",
    "sk_live_51NzQjK2eZvKYlo2C0U8",
)

# Bearer token that clients must supply to access protected API endpoints.
# Set the API_BEARER_TOKEN environment variable to a strong, random secret.
# If unset, all authenticated requests are rejected (fail-closed).
API_BEARER_TOKEN = os.getenv("API_BEARER_TOKEN")

