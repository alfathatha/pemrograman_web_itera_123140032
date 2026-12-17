"""Service layer untuk Product."""

from sqlalchemy import select

from ..models.category import Category
from ..models.product import Product
from .errors import NotFoundError


def _validate_category_exists(session, category_id):
    if session.get(Category, category_id) is None:
        raise NotFoundError("Category tidak ditemukan")


def get_all_products(session, category_id=None):
    stmt = select(Product).order_by(Product.id)
    if category_id is not None:
        stmt = stmt.where(Product.category_id == category_id)
    return session.execute(stmt).scalars().all()


def get_product_by_id(session, product_id):
    product = session.get(Product, product_id)
    if product is None:
        raise NotFoundError("Product tidak ditemukan")
    return product


def create_product(session, data):
    _validate_category_exists(session, data["category_id"])

    product = Product(
        name=data["name"].strip(),
        description=data.get("description"),
        price=data["price"],
        stock=data.get("stock", 0),
        category_id=data["category_id"],
    )
    session.add(product)
    session.flush()
    return product


def update_product(session, product_id, data):
    product = get_product_by_id(session, product_id)

    if "category_id" in data:
        _validate_category_exists(session, data["category_id"])
        product.category_id = data["category_id"]
    if "name" in data:
        product.name = data["name"].strip()
    if "description" in data:
        product.description = data["description"]
    if "price" in data:
        product.price = data["price"]
    if "stock" in data:
        product.stock = data["stock"]

    session.flush()
    return product


def delete_product(session, product_id):
    product = get_product_by_id(session, product_id)
    session.delete(product)
    session.flush()
