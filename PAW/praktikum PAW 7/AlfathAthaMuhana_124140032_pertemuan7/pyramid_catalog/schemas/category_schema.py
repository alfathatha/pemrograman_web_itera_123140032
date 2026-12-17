from marshmallow import Schema, fields, pre_load, validate


class CategorySchema(Schema):
    """Validasi input dan serialisasi output untuk Category."""

    id = fields.Integer(dump_only=True)
    name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100),
        error_messages={"required": "name wajib diisi."},
    )
    description = fields.String(allow_none=True, load_default=None)
    created_at = fields.DateTime(dump_only=True, format="iso")

    @pre_load
    def strip_name(self, data, **kwargs):
        if isinstance(data, dict) and isinstance(data.get("name"), str):
            data = dict(data)
            data["name"] = data["name"].strip()
        return data
