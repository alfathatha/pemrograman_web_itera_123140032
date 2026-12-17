"""Test endpoint REST API Category dan Product."""

import json


def create_category(client, name="Elektronik", description="Perangkat elektronik"):
    response = client(
        "POST",
        "/api/v1/categories",
        {"name": name, "description": description},
        status=201,
    )
    return json.loads(response.body)


def test_create_and_read_category(client):
    category = create_category(client)
    assert category["name"] == "Elektronik"
    assert category["id"] == 1
    assert category["created_at"] is not None

    detail = client("GET", f"/api/v1/categories/{category['id']}", status=200)
    assert json.loads(detail.body)["description"] == "Perangkat elektronik"

    listing = client("GET", "/api/v1/categories", status=200)
    assert len(json.loads(listing.body)) == 1


def test_category_validation_update_and_delete(client):
    invalid = client(
        "POST",
        "/api/v1/categories",
        {"name": "   "},
        status=400,
    )
    assert "details" in json.loads(invalid.body)

    category = create_category(client)
    duplicate = client(
        "POST",
        "/api/v1/categories",
        {"name": "Elektronik"},
        status=400,
    )
    assert "error" in json.loads(duplicate.body)

    updated = client(
        "PUT",
        f"/api/v1/categories/{category['id']}",
        {"name": "Elektronik & Gadget"},
        status=200,
    )
    assert json.loads(updated.body)["name"] == "Elektronik & Gadget"

    deleted = client("DELETE", f"/api/v1/categories/{category['id']}", status=204)
    assert deleted.body == b""

    missing = client("GET", f"/api/v1/categories/{category['id']}", status=404)
    assert "error" in json.loads(missing.body)


def test_product_crud_and_filter(client):
    category = create_category(client)

    created = client(
        "POST",
        "/api/v1/products",
        {
            "name": "Laptop",
            "description": "Laptop 14 inci",
            "price": 12500000,
            "stock": 3,
            "category_id": category["id"],
        },
        status=201,
    )
    product = json.loads(created.body)
    assert product["name"] == "Laptop"
    assert product["category_id"] == category["id"]

    detail = client("GET", f"/api/v1/products/{product['id']}", status=200)
    assert json.loads(detail.body)["price"] == 12500000

    updated = client(
        "PUT",
        f"/api/v1/products/{product['id']}",
        {"price": 13000000, "stock": 5},
        status=200,
    )
    updated_json = json.loads(updated.body)
    assert updated_json["price"] == 13000000
    assert updated_json["stock"] == 5

    listing = client(
        "GET", f"/api/v1/products?category_id={category['id']}", status=200
    )
    assert len(json.loads(listing.body)) == 1

    client("DELETE", f"/api/v1/products/{product['id']}", status=204)
    client("GET", f"/api/v1/products/{product['id']}", status=404)


def test_product_requires_valid_data_and_existing_category(client):
    invalid = client(
        "POST",
        "/api/v1/products",
        {"name": "Laptop", "price": -10, "stock": -1, "category_id": 99},
        status=400,
    )
    assert "details" in json.loads(invalid.body)

    category = create_category(client)
    missing_category = client(
        "POST",
        "/api/v1/products",
        {"name": "Laptop", "price": 1000, "category_id": 999},
        status=404,
    )
    assert json.loads(missing_category.body)["error"] == "Category tidak ditemukan"

    created = client(
        "POST",
        "/api/v1/products",
        {
            "name": "Laptop",
            "price": 12500000,
            "stock": 3,
            "category_id": category["id"],
        },
        status=201,
    )
    assert json.loads(created.body)["category_id"] == category["id"]


def test_delete_category_blocked_when_has_product(client):
    category = create_category(client)
    client(
        "POST",
        "/api/v1/products",
        {
            "name": "Laptop",
            "price": 1000,
            "category_id": category["id"],
        },
        status=201,
    )

    blocked = client(
        "DELETE", f"/api/v1/categories/{category['id']}", status=400
    )
    assert "masih memiliki product" in json.loads(blocked.body)["error"]


def test_products_filter_rejects_non_integer_category_id(client):
    response = client("GET", "/api/v1/products?category_id=abc", status=400)
    assert "category_id" in json.loads(response.body)["error"]


def test_health_endpoint(client):
    response = client("GET", "/health", status=200)
    assert json.loads(response.body)["status"] == "ok"
