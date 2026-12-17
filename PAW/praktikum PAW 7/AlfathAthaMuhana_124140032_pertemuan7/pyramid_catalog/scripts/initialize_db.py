"""Seed data contoh setelah migrasi Alembic dipasang.

Pemakaian:
    alembic upgrade head
    python -m pyramid_catalog.scripts.initialize_db development.ini --seed
"""

import argparse
import sys

from pyramid.paster import bootstrap, setup_logging

from pyramid_catalog.models import Category, Product


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("config_uri", help="Contoh: development.ini")
    parser.add_argument("--seed", action="store_true", help="Isi data contoh")
    return parser.parse_args(argv[1:])


def seed(dbsession):
    if dbsession.query(Category).count() > 0:
        return

    electronics = Category(name="Elektronik", description="Perangkat elektronik")
    buku = Category(name="Buku", description="Buku dan alat tulis")
    dbsession.add_all([electronics, buku])
    dbsession.flush()

    dbsession.add_all(
        [
            Product(
                name="Laptop",
                description="Laptop 14 inci",
                price=12500000,
                stock=3,
                category=electronics,
            ),
            Product(
                name="Smartphone",
                description="Smartphone flagship",
                price=8900000,
                stock=5,
                category=electronics,
            ),
            Product(
                name="Modul 12",
                description="Modul Pemrograman Web",
                price=150000,
                stock=20,
                category=buku,
            ),
        ]
    )


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    with env["request"].tm:
        dbsession = env["request"].dbsession
        if args.seed:
            seed(dbsession)
        dbsession.flush()


if __name__ == "__main__":
    main()
