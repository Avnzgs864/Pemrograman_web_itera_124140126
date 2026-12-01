"""Skema Marshmallow untuk resource ``Product``."""

from marshmallow import Schema, fields, validate

from .category import CategorySchema


class ProductSchema(Schema):
    """Validasi input (load) sekaligus serialisasi output (dump) Product."""

    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=150),
        error_messages={"required": "name wajib diisi"},
    )
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01),
        error_messages={"required": "price wajib diisi"},
    )
    stock = fields.Int(
        required=True,
        validate=validate.Range(min=0),
        error_messages={"required": "stock wajib diisi"},
    )
    category_id = fields.Int(
        required=True,
        error_messages={"required": "category_id wajib diisi"},
    )
    # Output: sertakan data kategori (read-only).
    category = fields.Nested(CategorySchema, dump_only=True)


class ProductUpdateSchema(Schema):
    """Validasi input untuk pembaruan parsial (PUT) Product."""

    name = fields.Str(validate=validate.Length(min=1, max=150))
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Int(validate=validate.Range(min=0))
    category_id = fields.Int()
