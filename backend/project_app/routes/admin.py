from flask import Blueprint, jsonify
from project_app.__init__ import db
from project_app.models import User, Recipe
from project_app.utils.decorators import admin_required

admin_bp = Blueprint('admin', __name__)

#שליפת השתמשים הממתינים לאישור העלאת תוכן
@admin_bp.route('/admin/pending_users', methods=['GET'])
@admin_required
def get_pending_users():
    """
    שולפת את כל המשתמשים שביקשו להיות מעלי מתכונים וטרם אושרו.

    Returns: רשימת משתמשים עם מזהה, שם ומייל.
    """
    pending = User.query.filter_by(has_requested_uploader=True, is_approved_uploader=False).all()
    return jsonify([{'id': u.id, 'username': u.username, 'email': u.email} for u in pending]), 200

#אישור משתמש כמעלה תוכן
@admin_bp.route('/admin/approve_user/<int:user_id>', methods=['POST'])
@admin_required
def approve_user(user_id):
    """
    מאשרת משתמש כמעלה מתכונים ומשנה את התפקיד שלו ל-'Uploader'.

    Args:
        user_id (int): מזהה המשתמש לאישור.

    Returns: הודעת הצלחה הכוללת את שם המשתמש.
    """
    #שליפת משתמש לפי id ושמירת נתונים חדשים באובייקט ששלפנו
    user = User.query.get_or_404(user_id)
    user.is_approved_uploader = True
    user.has_requested_uploader = False
    user.role = 'Uploader'
    db.session.commit()
    return jsonify({'message': f'המשתמש {user.username} אושר'}), 200

#מחיקת מתכון
@admin_bp.route('/admin/recipes/<int:recipe_id>', methods=['DELETE'])
@admin_required
def delete_recipe(recipe_id):
    """
    מוחקת מתכון מהמסד. פעולה זו תפעיל אוטומטית גם את מחיקת התמונות (דרך ה-Models).

    Args:
        recipe_id (int): מזהה המתכון למחיקה.

    Returns: הודעת אישור על מחיקה.
    """
    try:
        recipe = Recipe.query.get_or_404(recipe_id)
        db.session.delete(recipe)
        db.session.commit()
        return jsonify({'message': 'המתכון נמחק בהצלחה ממסד הנתונים'}), 200
    except Exception as e:
        db.session.rollback()
        print(f"Error deleting recipe {recipe_id}: {e}")
        return jsonify({'message': 'קרתה תקלה בתהליך מחיקת המתכון מהשרת'}), 500