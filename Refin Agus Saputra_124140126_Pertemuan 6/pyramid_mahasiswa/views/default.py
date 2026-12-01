"""View halaman utama dan dokumentasi singkat endpoint."""

from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home(request):
    """Menampilkan ringkasan API beserta daftar endpoint yang tersedia."""
    return {
        "application": "RESTful API Manajemen Mahasiswa & Matakuliah",
        "framework": "Pyramid",
        "endpoints": {
            "mahasiswa": [
                "GET    /api/mahasiswa",
                "GET    /api/mahasiswa/{id}",
                "POST   /api/mahasiswa",
                "PUT    /api/mahasiswa/{id}",
                "DELETE /api/mahasiswa/{id}",
            ],
            "matakuliah": [
                "GET    /api/matakuliah",
                "GET    /api/matakuliah/{id}",
                "POST   /api/matakuliah",
                "PUT    /api/matakuliah/{id}",
                "DELETE /api/matakuliah/{id}",
            ],
        },
    }
