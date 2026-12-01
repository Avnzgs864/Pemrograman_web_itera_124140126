"""View untuk halaman root: dokumentasi singkat daftar endpoint."""

from pyramid.view import view_config

ENDPOINTS = [
    {"method": "GET", "path": "/api/categories", "description": "Daftar kategori"},
    {"method": "POST", "path": "/api/categories", "description": "Buat kategori"},
    {
        "method": "GET",
        "path": "/api/categories/{id}",
        "description": "Detail kategori",
    },
    {
        "method": "PUT",
        "path": "/api/categories/{id}",
        "description": "Ubah kategori",
    },
    {
        "method": "DELETE",
        "path": "/api/categories/{id}",
        "description": "Hapus kategori",
    },
    {"method": "GET", "path": "/api/products", "description": "Daftar produk"},
    {"method": "POST", "path": "/api/products", "description": "Buat produk"},
    {
        "method": "GET",
        "path": "/api/products/{id}",
        "description": "Detail produk",
    },
    {"method": "PUT", "path": "/api/products/{id}", "description": "Ubah produk"},
    {
        "method": "DELETE",
        "path": "/api/products/{id}",
        "description": "Hapus produk",
    },
]


@view_config(route_name="home", renderer="json")
def home(request):
    """Menampilkan identitas praktikan dan daftar endpoint REST API."""
    return {
        "application": "Katalog Produk REST API",
        "praktikan": {
            "nama": "Refin Agus Saputra",
            "nim": "124140126",
            "kelas": "RA",
        },
        "description": (
            "RESTful API dengan dua model berelasi (Category & Product), "
            "validasi Marshmallow, service layer, Alembic, dan pytest."
        ),
        "endpoints": ENDPOINTS,
    }
