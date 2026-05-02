import json
import os
import shutil
from project_app.__init__ import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import event
from flask import current_app

#מחלקה בסיסית
class BaseModel(db.Model):
    """
    מחלקה בסיסית מופשטת לכל המודלים במערכת.

    Attributes:
        id (int): מזהה ייחודי לכל שורה בטבלה.
    """
    __abstract__ = True
    id = db.Column(db.Integer, primary_key=True)

    def save(self):
        """
        שומרת את המופע הנוכחי למסד הנתונים ומבצעת Commit.
        """
        db.session.add(self)
        db.session.commit()

#מחלקת משתמש
class User(BaseModel, UserMixin):
    """
    מודל המייצג משתמש במערכת (מנהל, מעלה מתכונים או קורא).

    Attributes:
        username (str): שם המשתמש.
        email (str): כתובת המייל (ייחודית).
        password (str): האש של הסיסמה המוצפנת.
        role (str): תפקיד המשתמש (Admin/Uploader/Reader).
        is_approved_uploader (bool): האם אושר כמעלה מתכונים.
        has_requested_uploader (bool): האם ביקש הרשאת העלאה.
    """
    __tablename__ = 'users'
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), default='Reader')
    is_approved_uploader = db.Column(db.Boolean, default=False)
    has_requested_uploader = db.Column(db.Boolean, default=False)

    recipes = db.relationship('Recipe', backref='author', lazy='dynamic', cascade="all, delete-orphan")
    ratings = db.relationship('Rating', backref='user', lazy='dynamic',cascade="all, delete-orphan")

    def set_password(self, password):
        """
        מצפינה סיסמה ושומרת אותה במודל.

        Args:
            password (str): סיסמת הטקסט הפשוטה של המשתמש.
        """
        self.password = generate_password_hash(password, method='pbkdf2:sha256', salt_length=16)

    def check_password(self, password):
        """
        בודקת האם הסיסמה שהוזנה תואמת לסיסמה השמורה.

        Args:
            password (str): סיסמה לבדיקה.

        Returns:
            bool: True אם הסיסמה נכונה, False אחרת.
        """
        return check_password_hash(self.password, password)

#מחלקת מתכון
class Recipe(BaseModel):
    """
    מודל המייצג מתכון במערכת.

    Attributes:
        user_id (int): מזהה המשתמש שיצר את המתכון.
        title (str): כותרת המתכון.
        instructions (str): הוראות הכנה.
        type (str): סוג המתכון (Dairy/Meat/Parve).
        image_path (str): נתיב לתמונה הראשית.
        variation_paths_json (str): רשימת נתיבים לתמונות נוספות בפורמט JSON.
    """
    __tablename__ = 'recipes'
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    instructions = db.Column(db.Text, nullable=False)
    type = db.Column(db.String(20), nullable=False, default='Parve')
    image_path = db.Column(db.String(200), nullable=True)
    variation_paths_json = db.Column(db.Text, nullable=True)

    ingredients = db.relationship('IngredientEntry', backref='recipe', lazy=True, cascade="all, delete-orphan")
    ratings = db.relationship('Rating', backref='recipe', lazy='dynamic', cascade="all, delete-orphan")

    @property
    def average_rating(self):
        """
        מחשבת את ממוצע הדירוגים של המתכון.

        Returns:
            float: ממוצע מעוגל לספרה אחת אחרי הנקודה.
        """
        all_ratings = [r.score for r in self.ratings.all()]
        return round(sum(all_ratings) / len(all_ratings), 1) if all_ratings else 0

    @property
    def ratings_count(self):
        """
        סופרת כמה דירוגים ניתנו למתכון.

        Returns:
            int: כמות הדירוגים.
        """
        return self.ratings.count()

    def set_variations(self, list_of_paths):
        """
        הופכת רשימת נתיבים למחרוזת JSON ושומרת אותה.

        Args:
            list_of_paths (list): רשימה של נתיבי תמונות.
        """
        self.variation_paths_json = json.dumps(list_of_paths)

    def get_variations(self):
        """
        טוענת את נתיבי התמונות הנוספות ממבנה ה-JSON.

        Returns:
            list: רשימת נתיבים.
        """
        return json.loads(self.variation_paths_json) if self.variation_paths_json else []

#מחלקת רכיב
class IngredientEntry(BaseModel):
    """
    מודל המייצג רכיב בודד בתוך מתכון.

    Attributes:
        recipe_id (int): מזהה המתכון אליו הרכיב שייך.
        product (str): שם המוצר.
        amount (float): כמות.
        unit (str): יחידת מידה (גרם, כוס, וכו').
    """
    __tablename__ = 'ingredient_entries'
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipes.id'), nullable=False)
    product = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(50), nullable=False)

#מחלקת דרוג
class Rating(BaseModel):
    """
    מודל המייצג דירוג וביקורת שנתן משתמש למתכון.

    Attributes:
        recipe_id (int): מזהה המתכון המדורג.
        user_id (int): מזהה המשתמש המדרג.
        score (int): ניקוד (1-5).
        comment (str): הערה טקסטואלית אופציונלית.
    """
    __tablename__ = 'ratings'
    recipe_id = db.Column(db.Integer, db.ForeignKey('recipes.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text, nullable=True)
    __table_args__ = (db.UniqueConstraint('user_id', 'recipe_id', name='_user_recipe_rating_uc'),)

#מאזין למחיקה אוטומטית של תמונות בעת מחיקת מתכון
@event.listens_for(Recipe, 'after_delete')
def auto_delete_recipe_folder(mapper, connection,target):
    """
    מאזין למחיקת מתכון ומוחק אוטומטית את תיקיית התמונות שלו מהשרת.

    Args:
        target (Recipe): מופע המתכון שנמחק.
    """
    #חיפוש נתיב התקייה ע"י os ומחיקתה
    recipe_dir = os.path.join(current_app.root_path, 'static/uploads', f'recipe_{target.id}')
    if os.path.exists(recipe_dir):
        try:
            shutil.rmtree(recipe_dir)
            print(f"Directory {recipe_dir} deleted successfully.")
        except Exception as e:
            print(f"Error deleting directory: {e}")
