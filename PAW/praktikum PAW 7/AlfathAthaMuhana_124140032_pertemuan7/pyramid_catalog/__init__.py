"""Entry point aplikasi Pyramid."""

import os
from pathlib import Path

from dotenv import load_dotenv
from pyramid.config import Configurator
from pyramid.httpexceptions import HTTPException
from pyramid.response import Response


ROOT_DIR = Path(__file__).resolve().parent.parent


def cors_tween_factory(handler, registry):
    """Tambahkan header CORS agar frontend React bisa memanggil API."""

    def cors_tween(request):
        if request.method == "OPTIONS":
            response = Response(status=204)
        else:
            try:
                response = handler(request)
            except HTTPException as exc:
                response = exc

        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Accept"
        return response

    return cors_tween


def main(global_config, **settings):
    """Factory WSGI utama untuk `pserve development.ini`."""
    load_dotenv(ROOT_DIR / ".env")

    database_url = os.getenv("DATABASE_URL")
    if database_url and not settings.get("testing"):
        settings["sqlalchemy.url"] = database_url

    with Configurator(settings=settings) as config:
        config.include(".models")
        config.include(".routes")
        config.add_tween("pyramid_catalog.cors_tween_factory")
        config.scan()
    return config.make_wsgi_app()
