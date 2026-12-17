"""Service layer untuk Category.

Semua logika bisnis dan akses database Category ada di sini.
Views hanya menerima request, memvalidasi dengan Marshmallow,
lalu memanggil service dan mengembalikan response.
"""

from sqlalchemy import select

from ..models.category import Category
from .errors import ConflictError, NotFoundError


def get_all_categories(session):
    stmt = select(Category).order_by(Category.id)
    return session.execute(stmt).scalars().all()


def get_category_by_id(session, category_id):
    category = session.get(Category, category_id)
    if category is None:
        raise NotFoundError("Category tidak ditemukan")
    return category


def _name_in_use(session, name, exclude_id=None):
    stmt = select(Category).where(Category.name == name)
    existing = session.execute(stmt).scalar_one_or_none()
    return existing is not None and existing.id != exclude_id


def create_category(session, data):
    name = data["name"].strip()
    if _name_in_use(session, name):
        raise ConflictError("Nama category sudah digunakan")

    category = Category(name=name, description=data.get("description"))
    session.add(category)
    session.flush()
    return category


def update_category(session, category_id, data):
    category = get_category_by_id(session, category_id)

    if "name" in data:
        name = data["name"].strip()
        if _name_in_use(session, name, exclude_id=category_id):
            raise ConflictError("Nama category sudah digunakan")
        category.name = name
    if "description" in data:
        category.description = data["description"]

    session.flush()
    return category


def delete_category(session, category_id):
    category = get_category_by_id(session, category_id)

    # Aturan bisnis: category yang masih punya product tidak boleh dihapus.
    if category.products:
        raise ConflictError("Category tidak dapat dihapus karena masih memiliki product")

    session.delete(category)
    session.flush()
