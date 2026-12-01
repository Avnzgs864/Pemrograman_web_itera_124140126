import os

from setuptools import find_packages, setup

here = os.path.abspath(os.path.dirname(__file__))

with open(os.path.join(here, "README.md"), encoding="utf-8") as f:
    README = f.read()

requires = [
    "pyramid>=2.0",
    "pyramid_tm",
    "sqlalchemy>=2.0",
    "zope.sqlalchemy",
    "transaction",
    "waitress",
    "alembic",
    "marshmallow>=3.18,<4",
    "python-dotenv",
    # Driver PostgreSQL (dipakai bila DATABASE_URL mengarah ke PostgreSQL).
    "psycopg2-binary",
]

tests_require = [
    "pytest",
    "webtest",
]

setup(
    name="pyramid_katalog",
    version="1.0.0",
    description="RESTful API Katalog Produk (Category & Product) - Pyramid",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Refin Agus Saputra",
    author_email="revinagussaputra@gmail.com",
    url="https://github.com/Avnzgs864/Pemrograman_web_itera_124140126",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    extras_require={"testing": tests_require},
    entry_points={
        "paste.app_factory": [
            "main = pyramid_katalog:main",
        ],
    },
)