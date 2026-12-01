"""Unit test endpoint CRUD resource ``Product`` (relasi ke Category)."""


def create_category(app, name="Elektronik"):
    """Helper: membuat kategori lewat endpoint POST."""
    response = app.post_json(
        "/api/categories",
        {"name": name, "description": "Kategori uji produk"},
    )
    assert response.status_int == 201
    return response.json["data"]


def create_product(app, category_id, name="Laptop", price=8500000, stock=10):
    """Helper: membuat produk lewat endpoint POST."""
    response = app.post_json(
        "/api/products",
        {
            "name": name,
            "price": price,
            "stock": stock,
            "category_id": category_id,
        },
    )
    assert response.status_int == 201
    return response.json["data"]


def test_create_product_with_relationship(app):
    """POST /api/products menyimpan FK dan menampilkan relasi category."""
    category = create_category(app)
    product = create_product(app, category["id"])

    assert product["name"] == "Laptop"
    assert product["price"] == 8500000
    assert product["stock"] == 10
    assert product["category_id"] == category["id"]
    assert product["category"]["id"] == category["id"]
    assert product["category"]["name"] == "Elektronik"


def test_list_and_filter_products(app):
    """GET /api/products dan filter ?category_id=."""
    elektronik = create_category(app, name="Elektronik")
    pakaian = create_category(app, name="Pakaian")
    create_product(app, elektronik["id"], name="Laptop")
    create_product(
        app,
        pakaian["id"],
        name="Kemeja",
        price=175000,
        stock=40,
    )

    response = app.get("/api/products")
    assert response.status_int == 200
    assert response.json["count"] == 2

    response = app.get(f"/api/products?category_id={elektronik['id']}")
    assert response.status_int == 200
    assert response.json["count"] == 1
    assert response.json["data"][0]["name"] == "Laptop"
    assert all(
        item["category_id"] == elektronik["id"]
        for item in response.json["data"]
    )


def test_get_product_detail_and_not_found(app):
    """GET /api/products/{id} untuk data ada dan tidak ada."""
    category = create_category(app)
    product = create_product(app, category["id"])

    response = app.get(f"/api/products/{product['id']}")
    assert response.status_int == 200
    assert response.json["data"]["name"] == "Laptop"

    response = app.get("/api/products/999999", expect_errors=True)
    assert response.status_int == 404


def test_update_and_delete_product(app):
    """PUT lalu DELETE /api/products/{id}."""
    category = create_category(app)
    product = create_product(app, category["id"])

    response = app.put_json(
        f"/api/products/{product['id']}",
        {"price": 7000000, "stock": 5},
    )
    assert response.status_int == 200
    assert response.json["data"]["price"] == 7000000
    assert response.json["data"]["stock"] == 5

    response = app.delete(f"/api/products/{product['id']}")
    assert response.status_int == 200
    assert response.json["data"]["id"] == product["id"]

    response = app.get(f"/api/products/{product['id']}", expect_errors=True)
    assert response.status_int == 404


def test_create_product_validation_error(app):
    """POST produk tanpa ``price`` harus 400."""
    category = create_category(app)

    response = app.post_json(
        "/api/products",
        {"name": "Tanpa Harga", "stock": 1, "category_id": category["id"]},
        expect_errors=True,
    )
    assert response.status_int == 400
    assert "price" in response.json["errors"]


def test_create_product_invalid_category(app):
    """POST produk dengan ``category_id`` tidak ada harus 400."""
    response = app.post_json(
        "/api/products",
        {
            "name": "Kategori Salah",
            "price": 1000,
            "stock": 1,
            "category_id": 999999,
        },
        expect_errors=True,
    )
    assert response.status_int == 400
    assert response.json["status"] == "error"
    assert "tidak ditemukan" in response.json["message"]
