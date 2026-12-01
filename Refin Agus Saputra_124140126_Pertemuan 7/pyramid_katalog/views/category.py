"""View (controller) untuk resource ``Category``.

View hanya menangani lapisan HTTP: membaca request, memanggil service layer,
lalu membentuk response JSON. Logika bisnis berada di
``pyramid_katalog.services.category_service``.
"""

from marshmallow import ValidationError
from pyramid.view import view_config

from ..schemas.category import CategorySchema, CategoryUpdateSchema
from ..services.category_service import CategoryService
from ..services.exceptions import ServiceError
from .helpers import (
    json_body,
    parse_id,
    service_error_response,
    validation_error_response,
)

category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)
category_update_schema = CategoryUpdateSchema()


@view_config(route_name="category_list", renderer="json")
def list_categories(request):
    """GET /api/categories - daftar seluruh kategori."""
    items = CategoryService(request.dbsession).list()
    return {
        "status": "success",
        "count": len(items),
        "data": categories_schema.dump(items),
    }


@view_config(route_name="category_create", renderer="json")
def create_category(request):
    """POST /api/categories - membuat kategori baru."""
    body = json_body(request)
    if body is None:
        request.response.status = 400
        return {
            "status": "error",
            "message": "Body harus berupa JSON object yang valid",
        }

    try:
        data = category_schema.load(body)
    except ValidationError as error:
        return validation_error_response(request, error)

    try:
        category = CategoryService(request.dbsession).create(data)
    except ServiceError as error:
        return service_error_response(request, error)

    request.response.status = 201
    return {
        "status": "success",
        "message": "Kategori berhasil dibuat",
        "data": category_schema.dump(category),
    }


@view_config(route_name="category_detail", renderer="json")
def get_category(request):
    """GET /api/categories/{id} - detail satu kategori."""
    category_id = parse_id(request)
    category = (
        CategoryService(request.dbsession).get(category_id)
        if category_id is not None
        else None
    )
    if category is None:
        request.response.status = 404
        return {"status": "error", "message": "Kategori tidak ditemukan"}

    return {"status": "success", "data": category_schema.dump(category)}


@view_config(route_name="category_update", renderer="json")
def update_category(request):
    """PUT /api/categories/{id} - memperbarui kategori (partial)."""
    category_id = parse_id(request)
    service = CategoryService(request.dbsession)
    category = service.get(category_id) if category_id is not None else None
    if category is None:
        request.response.status = 404
        return {"status": "error", "message": "Kategori tidak ditemukan"}

    body = json_body(request)
    if body is None:
        request.response.status = 400
        return {
            "status": "error",
            "message": "Body harus berupa JSON object yang valid",
        }

    try:
        data = category_update_schema.load(body)
    except ValidationError as error:
        return validation_error_response(request, error)

    try:
        category = service.update(category, data)
    except ServiceError as error:
        return service_error_response(request, error)

    return {
        "status": "success",
        "message": "Kategori berhasil diperbarui",
        "data": category_schema.dump(category),
    }


@view_config(route_name="category_delete", renderer="json")
def delete_category(request):
    """DELETE /api/categories/{id} - menghapus kategori."""
    category_id = parse_id(request)
    service = CategoryService(request.dbsession)
    category = service.get(category_id) if category_id is not None else None
    if category is None:
        request.response.status = 404
        return {"status": "error", "message": "Kategori tidak ditemukan"}

    data = category_schema.dump(category)
    service.delete(category)
    return {
        "status": "success",
        "message": "Kategori berhasil dihapus",
        "data": data,
    }
