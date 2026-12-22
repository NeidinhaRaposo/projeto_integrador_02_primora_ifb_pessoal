"""Perfil descartável para testes locais, sem credenciais nem servidor externo."""
from secrets import token_urlsafe

from .settings import *  # noqa: F403

# Cada processo recebe outra chave e uma base vazia, apenas em memória.
SECRET_KEY = token_urlsafe(48)
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
