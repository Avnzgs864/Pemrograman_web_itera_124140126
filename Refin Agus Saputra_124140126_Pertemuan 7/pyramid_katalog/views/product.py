"""View (controller) untuk resource ``Product``.

View hanya menangani lapisan HTTP: membaca request, memanggil service layer,
lalu membentuk response JSON. Logika bisnis berada di
``pyramid_katalog.services.product_service``.
"""

from marshmallow import ValidationError
from pyramid.view import view_config

from ..schemas.product import ProductSchema, ProductUpdateSchema
from ..services.exceptions import ServiceError
from ..services.product_service import ProductService
from .helpers import (
    json_body,
    parse_id,
    service_error_response,
    validation_error_response,
)

product_schema = ProductSchema()
products_schema = ProductSchema(many=True)
product_update_schema = ProductUpdateSchema()


@view_config(route_name="product_list", renderer="json")
def list_products(request):
    """GET /api/products - daftar produk (opsional filter ?category_id=)."""
    category_id = request.params.get("category_id")
    if category_id is not None:
        try:
            category_id = int(category_id)
        except (TypeError, ValueError):
            request.response.status = 400
            return {
                "status": "error",
                "message": "Query category_id harus berupa bilangan bulat",
            }

    items = ProductService(request.dbsession).list(category_id)
    return {
        "status": "success",
        "count": len(items),
        "data": products_schema.dump(items),
    }


@view_config(route_name="product_create", renderer="json")
def create_product(request):
    """POST /api/products - membuat produk baru."""
    body = json_body(request)
    if body is None:
        request.response.status = 400
        return {
            "status": "error",
            "message": "Body harus berupa JSON object yang valid",
        }

    try:
        data = product_schema.load(body)
    except ValidationError as error:
        return validation_error_response(request, error)

    try:
        product = ProductService(request.dbsession).create(data)
    except ServiceError as error:
        return service_error_response(request, error)

    request.response.status = 201
    return {
        "status": "success",
        "message": "Produk berhasil dibuat",
        "data": product_schema.dump(product),
    }


@view_config(route_name="product_detail", renderer="json")
def get_product(request):
    """GET /api/products/{id} - detail satu produk."""
    product_id = parse_id(request)
    product = (
        ProductService(request.dbsession).get(product_id)
        if product_id is not None
        else None
    )
    if product is None:
        request.response.status = 404
        return {"status": "error", "message": "Produk tidak ditemukan"}

    return {"status": "success", "data": product_schema.dump(product)}


@view_config(route_name="product_update", renderer="json")
def update_product(request):
    """PUT /api/products/{id} - memperbarui produk (partial)."""
    product_id = parse_id(request)
    service = ProductService(request.dbsession)
    product = service.get(product_id) if product_id is not None else None
    if product is None:
        request.response.status = 404
        return {"status": "error", "message": "Produk tidak ditemukan"}

    body = json_body(request)
    if body is None:
        request.response.status = 400
        return {
            "status": "error",
            "message": "Body harus berupa JSON object yang valid",
        }

    try:
        data = product_update_schema.load(body)
    except ValidationError as error:
        return validation_error_response(request, error)

    try:
        product = service.update(product, data)
    except ServiceError as error:
        return service_error_response(request, error)

    return {
        "status": "success",
        "message": "Produk berhasil diperbarui",
        "data": product_schema.dump(product),
    }


@view_config(route_name="product_delete", renderer="json")
def delete_product(request):
    """DELETE /api/products/{id} - menghapus produk."""
    product_id = parse_id(request)
    service = ProductService(request.dbsession)
    product = service.get(product_id) if product_id is not None else None
    if product is None:
        request.response.status = 404
        return {"status": "error", "message": "Produk tidak ditemukan"}

    data = product_schema.dump(product)
    service.delete(product)
    return {
        "status": "success",
        "message": "Produk berhasil dihapus",
        "data": data,
    }
