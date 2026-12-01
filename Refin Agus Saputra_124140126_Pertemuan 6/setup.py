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
    # Driver PostgreSQL (dipakai pada production.ini).
    "psycopg2-binary",
]

setup(
    name="pyramid_mahasiswa",
    version="1.0.0",
    description="RESTful API Manajemen Mahasiswa dan Matakuliah (Pyramid)",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Refin Agus Saputra",
    author_email="revinagussaputra@gmail.com",
    url="https://github.com/Avnzgs864/Pemrograman_web_itera_124140126",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    entry_points={
        "paste.app_factory": [
            "main = pyramid_mahasiswa:main",
        ],
    },
)
