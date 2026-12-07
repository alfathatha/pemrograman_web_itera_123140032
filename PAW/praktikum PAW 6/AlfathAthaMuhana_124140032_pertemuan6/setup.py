from setuptools import setup, find_packages

setup(
    name='pyramid_mahasiswa',
    version='0.0',
    description='Aplikasi RESTful API Manajemen Matakuliah',
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=[
        'pyramid',
        'pyramid_tm',
        'pyramid_retry',
        'waitress',
        'sqlalchemy',
        'zope.sqlalchemy',
        'psycopg2-binary',
        'alembic',
    ],
    entry_points={
        'paste.app_factory': [
            'main = pyramid_mahasiswa:main',
        ],
        'console_scripts': [
            'initialize_db = pyramid_mahasiswa.scripts.initialize_db:main',
        ],
    },
)
