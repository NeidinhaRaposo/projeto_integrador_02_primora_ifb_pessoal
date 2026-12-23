"""Configuração do estágio individual para execução local em PostgreSQL."""
import os
from pathlib import Path

from dotenv import dotenv_values

BASE_DIR = Path(__file__).resolve().parent.parent
# Variáveis fornecidas ao processo prevalecem sobre o arquivo local privado.
ambiente = {**dotenv_values(BASE_DIR / ".env.individual"), **os.environ}
SECRET_KEY = ambiente.get("DJANGO_SECRET_KEY", "")
DEBUG = ambiente.get("DJANGO_DEBUG") == "1"
ALLOWED_HOSTS = ["127.0.0.1", "localhost", "[::1]"]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'carteira.apps.CarteiraConfig',
    'rest_framework',
    'rest_framework.authtoken',
    'drf_spectacular',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'estagio.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Prioriza a apresentação da API navegável sem modificar os pacotes instalados.
        'DIRS': [BASE_DIR / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'estagio.wsgi.application'


# O perfil de ensaio substitui apenas esta conexão e a chave de desenvolvimento.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "HOST": ambiente.get("DB_HOST", "127.0.0.1"),
        "PORT": ambiente.get("DB_PORT", "5432"),
        "NAME": ambiente.get("DB_NAME", ""),
        "USER": ambiente.get("DB_USER", ""),
        "PASSWORD": ambiente.get("DB_PASSWORD", ""),
        "OPTIONS": {"connect_timeout": 5},
    }
}

# Validadores fornecidos pelo Django para senhas de usuários.
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"

# O token identifica o consumidor da API. A sessão do admin é independente.
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticatedOrReadOnly"],
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework.authentication.TokenAuthentication"],
}
SPECTACULAR_SETTINGS = {
    # O template usa um script clássico. A versão flutuante exigiu módulos no Firefox.
    "REDOC_DIST": "https://cdn.jsdelivr.net/npm/redoc@2.1.5",
    "TITLE": "API REST — Projeto Primora",
    "VERSION": "1.0",
    "DESCRIPTION": "Consultas públicas e manutenção autenticada da carteira comercial.",
    "SERVE_INCLUDE_SCHEMA": False,
    # Distingue credenciais de entrada do token devolvido ao consumidor.
    "COMPONENT_SPLIT_REQUEST": True,
}
