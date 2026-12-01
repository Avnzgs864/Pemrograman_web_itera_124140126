"""Konfigurasi URL routing (URL Dispatch) aplikasi.

Setiap operasi CRUD didaftarkan sebagai route tersendiri dengan predikat
``request_method`` yang sesuai.
"""


def includeme(config):
    """Mendaftarkan seluruh route aplikasi beserta predikat HTTP method."""
    config.add_route("home", "/")

    # ------------------------- Category -------------------------- #
    config.add_route(
        "category_list", "/api/categories", request_method="GET"
    )
    config.add_route(
        "category_create", "/api/categories", request_method="POST"
    )
    config.add_route(
        "category_detail", "/api/categories/{id}", request_method="GET"
    )
    config.add_route(
        "category_update", "/api/categories/{id}", request_method="PUT"
    )
    config.add_route(
        "category_delete", "/api/categories/{id}", request_method="DELETE"
    )

    # -------------------------- Product -------------------------- #
    config.add_route(
        "product_list", "/api/products", request_method="GET"
    )
    config.add_route(
        "product_create", "/api/products", request_method="POST"
    )
    config.add_route(
        "product_detail", "/api/products/{id}", request_method="GET"
    )
    config.add_route(
        "product_update", "/api/products/{id}", request_method="PUT"
    )
    config.add_route(
        "product_delete", "/api/products/{id}", request_method="DELETE"
    )
