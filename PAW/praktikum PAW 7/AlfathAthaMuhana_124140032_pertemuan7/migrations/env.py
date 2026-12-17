"""Konfigurasi Alembic.

Mengimpor metadata model aplikasi agar autogenerate dan upgrade/downgrade
menggunakan skema yang sama dengan aplikasi.
"""

import os
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from dotenv import load_dotenv
from sqlalchemy import engine_from_config, pool

from pyramid_catalog.models import Base

ROOT_DIR = Path(__file__).resolve().parents[1]

config = context.config
load_dotenv(ROOT_DIR / ".env")

database_url = os.getenv("DATABASE_URL") or config.get_main_option("sqlalchemy.url")
if database_url.startswith("sqlite:///") and not database_url.startswith("sqlite:////"):
    db_path = database_url[len("sqlite:///"):]
    if db_path and not os.path.isabs(db_path):
        database_url = "sqlite:///" + (ROOT_DIR / db_path).as_posix()

config.set_main_option("sqlalchemy.url", database_url)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            render_as_batch=True,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
