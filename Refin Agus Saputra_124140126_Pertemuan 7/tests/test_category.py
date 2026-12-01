"""Unit test endpoint CRUD resource ``Category``."""

import pytest


def create_category(app, name="Elektronik", description="Kategori uji"):
    """Helper: membuat kategori lewat endpoint POST."""
    response = app.post_json(
        "/api/categories",
        {"name": name, "description": description},
    )
    assert response.status_int == 201
    return response.json["data"]


def test_create_and_list_category(app):
    """POST /api/categories lalu GET /api/categories."""
    created = create_category(app)
    assert created["name"] == "Elektronik"
    assert created["description"] == "Kategori uji"
    assert created["product_count"] == 0
    assert isinstance(created["id"], int)

    response = app.get("/api/categories")
    assert response.status_int == 200
    assert response.json["status"] == "success"
    assert response.json["count"] >= 1
    assert any(
        item["id"] == created["id"] for item in response.json["data"]
    )


def test_get_category_detail_and_not_found(app):
    """GET /api/categories/{id} untuk data ada dan tidak ada."""
    created = create_category(app, name="Pakaian")

    response = app.get(f"/api/categories/{created['id']}")
    assert response.status_int == 200
    assert response.json["data"]["name"] == "Pakaian"

    response = app.get("/api/categories/999999", expect_errors=True)
    assert response.status_int == 404
    assert response.json["status"] == "error"


def test_update_and_delete_category(app):
    """PUT lalu DELETE /api/categories/{id}."""
    created = create_category(app, name="Makanan")

    response = app.put_json(
        f"/api/categories/{created['id']}",
        {"name": "Makanan Ringan"},
    )
    assert response.status_int == 200
    assert response.json["data"]["name"] == "Makanan Ringan"

    response = app.delete(f"/api/categories/{created['id']}")
    assert response.status_int == 200
    assert response.json["status"] == "success"

    response = app.get(f"/api/categories/{created['id']}", expect_errors=True)
    assert response.status_int == 404


def test_delete_category_cascades_products(app):
    """Menghapus kategori harus ikut menghapus produk terkait (cascade)."""
    category = create_category(app, name="Kategori Cascade")
    product = app.post_json(
        "/api/products",
        {
            "name": "Produk Cascade",
            "price": 10000,
            "stock": 2,
            "category_id": category["id"],
        },
    ).json["data"]

    response = app.delete(f"/api/categories/{category['id']}")
    assert response.status_int == 200

    response = app.get(
        f"/api/products/{product['id']}",
        expect_errors=True,
    )
    assert response.status_int == 404

    response = app.get(f"/api/products?category_id={category['id']}")
    assert response.status_int == 200
    assert response.json["count"] == 0


def test_create_category_validation_error(app):
    """POST tanpa field wajib harus mengembalikan HTTP 400."""
    response = app.post_json(
        "/api/categories",
        {"description": "tanpa nama"},
        expect_errors=True,
    )
    assert response.status_int == 400
    assert response.json["status"] == "error"
    assert "name" in response.json["errors"]


def test_create_category_duplicate_name(app):
    """Nama kategori duplikat harus ditolak service layer (HTTP 400)."""
    create_category(app, name="Duplikat")

    response = app.post_json(
        "/api/categories",
        {"name": "Duplikat"},
        expect_errors=True,
    )
    assert response.status_int == 400
    assert response.json["status"] == "error"
    assert "sudah ada" in response.json["message"]


@pytest.mark.parametrize("payload", [{}, {"description": "x"}])
def test_create_category_missing_name(app, payload):
    """Beberapa variasi payload tanpa ``name`` tetap 400."""
    response = app.post_json(
        "/api/categories",
        payload,
        expect_errors=True,
    )
    assert response.status_int == 400
