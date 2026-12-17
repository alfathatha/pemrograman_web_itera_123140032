"""Views / Routes Category.

Lapisan presentasi: menerima request, validasi input via Marshmallow,
dan memanggil service layer untuk logika bisnis.
"""

import json

from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from ..schemas import CategorySchema
from ..services import category_service
from ..services.errors import ConflictError, NotFoundError


category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)


def _json_error(message, status):
    return Response(
        body=json.dumps({"error": message}),
        content_type="application/json",
        status=status,
    )


def _parse_json(request):
    try:
        payload = json.loads(request.body or b"{}")
    except (ValueError, TypeError):
        raise HTTPBadRequest(json_body={"error": "Body harus berupa JSON valid"})
    if not isinstance(payload, dict):
        raise HTTPBadRequest(json_body={"error": "Body harus berupa JSON object"})
    return payload


@view_config(route_name="categories", request_method="GET", renderer="json")
def list_categories(request):
    return categories_schema.dump(category_service.get_all_categories(request.dbsession))


@view_config(route_name="category", request_method="GET", renderer="json")
def get_category(request):
    try:
        category = category_service.get_category_by_id(
            request.dbsession, int(request.matchdict["id"])
        )
    except NotFoundError:
        raise HTTPNotFound(json_body={"error": "Category tidak ditemukan"})
    return category_schema.dump(category)


@view_config(route_name="categories", request_method="POST", renderer="json")
def create_category(request):
    payload = _parse_json(request)
    try:
        data = category_schema.load(payload)
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"error": "Validasi gagal", "details": exc.messages})

    try:
        category = category_service.create_category(request.dbsession, data)
    except ConflictError as exc:
        raise HTTPBadRequest(json_body={"error": str(exc)})
    request.response.status_int = 201
    return category_schema.dump(category)


@view_config(route_name="category", request_method="PUT", renderer="json")
def update_category(request):
    payload = _parse_json(request)
    try:
        data = category_schema.load(payload, partial=True)
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"error": "Validasi gagal", "details": exc.messages})

    if not data:
        raise HTTPBadRequest(json_body={"error": "Tidak ada field yang di-update"})

    try:
        category = category_service.update_category(
            request.dbsession, int(request.matchdict["id"]), data
        )
    except NotFoundError:
        raise HTTPNotFound(json_body={"error": "Category tidak ditemukan"})
    except ConflictError as exc:
        raise HTTPBadRequest(json_body={"error": str(exc)})
    return category_schema.dump(category)


@view_config(route_name="category", request_method="DELETE", renderer="json")
def delete_category(request):
    try:
        category_service.delete_category(request.dbsession, int(request.matchdict["id"]))
    except NotFoundError:
        raise HTTPNotFound(json_body={"error": "Category tidak ditemukan"})
    except ConflictError as exc:
        raise HTTPBadRequest(json_body={"error": str(exc)})
    return Response(status=204)
