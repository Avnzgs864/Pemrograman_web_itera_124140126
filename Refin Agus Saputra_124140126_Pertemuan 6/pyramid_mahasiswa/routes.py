"""Konfigurasi URL routing (URL Dispatch) aplikasi.

Setiap operasi CRUD didaftarkan sebagai route tersendiri dengan predikat
``request_method`` yang sesuai, sehingga pemetaan method HTTP -> view
didefinisikan secara eksplisit di sini.
"""


def includeme(config):
    """Mendaftarkan seluruh route aplikasi beserta predikat HTTP method."""
    config.add_route("home", "/")

    # ------------------------- Mahasiswa ------------------------- #
    config.add_route(
        "mahasiswa_list", "/api/mahasiswa", request_method="GET"
    )
    config.add_route(
        "mahasiswa_create", "/api/mahasiswa", request_method="POST"
    )
    config.add_route(
        "mahasiswa_detail", "/api/mahasiswa/{id}", request_method="GET"
    )
    config.add_route(
        "mahasiswa_update", "/api/mahasiswa/{id}", request_method="PUT"
    )
    config.add_route(
        "mahasiswa_delete", "/api/mahasiswa/{id}", request_method="DELETE"
    )

    # ------------------------- Matakuliah ------------------------ #
    config.add_route(
        "matakuliah_list", "/api/matakuliah", request_method="GET"
    )
    config.add_route(
        "matakuliah_create", "/api/matakuliah", request_method="POST"
    )
    config.add_route(
        "matakuliah_detail", "/api/matakuliah/{id}", request_method="GET"
    )
    config.add_route(
        "matakuliah_update", "/api/matakuliah/{id}", request_method="PUT"
    )
    config.add_route(
        "matakuliah_delete", "/api/matakuliah/{id}", request_method="DELETE"
    )
