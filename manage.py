#!/usr/bin/env python
"""Comandos de gestão do projeto estagio."""
import os
import sys


def main():
    """Encaminha os argumentos ao executor administrativo do Django."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'estagio.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Confira a instalação do Django na .venv do estágio.") from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
