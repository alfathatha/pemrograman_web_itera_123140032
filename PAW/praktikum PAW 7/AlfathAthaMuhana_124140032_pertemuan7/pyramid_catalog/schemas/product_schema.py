from marshmallow import Schema, fields, pre_load, validate


class ProductSchema(Schema):
    """Validasi input dan serialisasi output untuk Product."""

    id = fields.Integer(dump_only=True)
    name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=150),
        error_messages={"required": "name wajib diisi."},
    )
    description = fields.String(allow_none=True, load_default=None)
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0, min_inclusive=False),
        error_messages={
            "required": "price wajib diisi.",
            "invalid": "price harus berupa angka.",
        },
    )
    stock = fields.Integer(
        load_default=0,
        validate=validate.Range(min=0),
        error_messages={"invalid": "stock harus berupa bilangan bulat."},
    )
    category_id = fields.Integer(
        required=True,
        validate=validate.Range(min=1),
        error_messages={
            "required": "category_id wajib diisi.",
            "invalid": "category_id harus berupa bilangan bulat.",
        },
    )
    created_at = fields.DateTime(dump_only=True, format="iso")

    @pre_load
    def strip_name(self, data, **kwargs):
        if isinstance(data, dict) and isinstance(data.get("name"), str):
            data = dict(data)
            data["name"] = data["name"].strip()
        return data
