from marshmallow import Schema, fields, validate


class CategoryNestedSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(dump_only=True)


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    author = fields.String(required=True, validate=validate.Length(min=2, max=100))
    isbn = fields.String(required=True, validate=validate.Length(min=5, max=30))
    stock = fields.Integer(required=True, validate=validate.Range(min=0))
    summary = fields.String(validate=validate.Length(max=1000), allow_none=True)
    category_id = fields.Integer(required=True, validate=validate.Range(min=1))
    category = fields.Nested(CategoryNestedSchema, dump_only=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookCreateSchema(BookSchema):
    pass


class BookUpdateSchema(Schema):
    title = fields.String(validate=validate.Length(min=2, max=150))
    author = fields.String(validate=validate.Length(min=2, max=100))
    stock = fields.Integer(validate=validate.Range(min=0))
    summary = fields.String(validate=validate.Length(max=1000), allow_none=True)
    category_id = fields.Integer(validate=validate.Range(min=1))
    is_active = fields.Boolean()