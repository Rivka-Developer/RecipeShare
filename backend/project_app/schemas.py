from marshmallow import Schema, fields, validate

class IngredientSchema(Schema):
    """סכמה לאימות נתוני רכיב בודד במתכון."""
    product = fields.Str(required=True, validate=validate.Length(min=1))
    amount = fields.Float(required=True, validate=validate.Range(min=0.01))
    unit = fields.Str(required=True, validate=validate.Length(min=1))

class RecipeSchema(Schema):
    """סכמה לאימות נתוני מתכון מלא."""
    title = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    instructions = fields.Str(required=True, validate=validate.Length(min=10))
    type = fields.Str(load_default='Parve', validate=validate.OneOf(['Dairy', 'Meat', 'Parve']))
    ingredients = fields.List(fields.Nested(IngredientSchema), required=True, validate=validate.Length(min=1))

class RegisterSchema(Schema):
    """סכמה לאימות נתוני הרשמה של משתמש חדש."""
    username = fields.Str(required=True, validate=validate.Length(min=3, max=30))
    email = fields.Email(required=True, validate=[
            validate.Regexp(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
        ])
    password = fields.Str(required=True, validate=validate.Length(min=8))

class RatingSchema(Schema):
    """סכמה לאימות דירוג וביקורת."""
    score = fields.Int(required=True, validate=validate.Range(min=1, max=5))
    comment = fields.Str(validate=validate.Length(max=500))