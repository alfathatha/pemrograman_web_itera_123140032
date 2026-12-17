"""Views / Routes Product."""

import json

from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from ..schemas import ProductSchema
from ..services import product_service
from ..services.errors import ConflictError, NotFoundError


product_schema = ProductSchema()
products_schema = ProductSchema(many=True)


def _parse_json(request):
    try:
        payload = json.loads(request.body or b"{}")
    except (ValueError, TypeError):
        raise HTTPBadRequest(json_body={"error": "Body harus berupa JSON valid"})
    if not isinstance(payload, dict):
        raise HTTPBadRequest(json_body={"error": "Body harus berupa JSON object"})
    return payload


@view_config(route_name="products", request_method="GET", renderer="json")
def list_products(request):
    category_id = request.params.get("category_id")
    if category_id:
        try:
            category_id = int(category_id)
        except ValueError:
            raise HTTPBadRequest(
                json_body={"error": "category_id harus berupa bilangan bulat"}
            )
    else:
        category_id = None
    return products_schema.dump(
        product_service.get_all_products(request.dbsession, category_id)
    )


@view_config(route_name="product", request_method="GET", renderer="json")
def get_product(request):
    try:
        product = product_service.get_product_by_id(
            request.dbsession, int(request.matchdict["id"])
        )
    except NotFoundError:
        raise HTTPNotFound(json_body={"error": "Product tidak ditemukan"})
    return product_schema.dump(product)


@view_config(route_name="products", request_method="POST", renderer="json")
def create_product(request):
    payload = _parse_json(request)
    try:
        data = product_schema.load(payload)
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"error": "Validasi gagal", "details": exc.messages})

    try:
        product = product_service.create_product(request.dbsession, data)
    except NotFoundError:
        raise HTTPNotFound(json_body={"error": "Category tidak ditemukan"})
    except ConflictError as exc:
        raise HTTPBadRequest(json_body={"error": str(exc)})
    request.response.status_int = 201
    return product_schema.dump(product)


@view_config(route_name="product", request_method="PUT", renderer="json")
def update_product(request):
    payload = _parse_json(request)
    try:
        data = product_schema.load(payload, partial=True)
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"error": "Validasi gagal", "details": exc.messages})

    if not data:
        raise HTTPBadRequest(json_body={"error": "Tidak ada field yang di-update"})

    try:
        product = product_service.update_product(
            request.dbsession, int(request.matchdict["id"]), data
        )
    except NotFoundError as exc:
        raise HTTPNotFound(json_body={"error": str(exc)})
    except ConflictError as exc:
        raise HTTPBadRequest(json_body={"error": str(exc)})
    return product_schema.dump(product)


@view_config(route_name="product", request_method="DELETE", renderer="json")
def delete_product(request):
    try:
        product_service.delete_product(request.dbsession, int(request.matchdict["id"]))
    except NotFoundError:
        raise HTTPNotFound(json_body={"error": "Product tidak ditemukan"})
    return Response(status=204)
