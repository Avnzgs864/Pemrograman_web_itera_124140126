"""Skema Marshmallow untuk resource ``Category``."""

from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    """Validasi input (load) sekaligus serialisasi output (dump) Category."""

    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100),
        error_messages={"required": "name wajib diisi"},
    )
    description = fields.Str(
        load_default="",
        validate=validate.Length(max=255),
    )
    product_count = fields.Method("_product_count", dump_only=True)

    @staticmethod
    def _product_count(obj):
        """Jumlah produk dalam kategori (untuk output)."""
        return len(obj.products)


class CategoryUpdateSchema(Schema):
    """Validasi input untuk pembaruan parsial (PUT) Category."""

    name = fields.Str(validate=validate.Length(min=1, max=100))
    description = fields.Str(validate=validate.Length(max=255))
