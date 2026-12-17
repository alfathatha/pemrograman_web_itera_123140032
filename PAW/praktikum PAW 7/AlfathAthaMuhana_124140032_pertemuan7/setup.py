from setuptools import setup, find_packages

setup(
    name="pyramid_catalog",
    version="0.1",
    description="REST API Category dan Product dengan Pyramid, SQLAlchemy, Marshmallow, dan Alembic",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=[
        "pyramid",
        "pyramid_tm",
        "pyramid_retry",
        "waitress",
        "sqlalchemy>=2.0,<3.0",
        "zope.sqlalchemy",
        "alembic>=1.13,<2.0",
        "marshmallow>=3.20,<5.0",
        "python-dotenv",
        "psycopg2-binary",
    ],
    extras_require={
        "test": [
            "pytest>=8.0",
            "webtest",
        ],
    },
    entry_points={
        "paste.app_factory": [
            "main = pyramid_catalog:main",
        ],
        "console_scripts": [
            "initialize_db = pyramid_catalog.scripts.initialize_db:main",
        ],
    },
)
