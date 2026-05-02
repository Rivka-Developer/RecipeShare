from functools import wraps
from flask import jsonify
from flask_jwt_extended import jwt_required,get_jwt

#הרשאת מנהל
def admin_required(f):
    """
    דקורטור המוודא שלמשתמש יש הרשאת מנהל (Admin).

    Args:
        f: הפונקציה המוגנת.

    Returns:
        function: הפונקציה המקורית אם המשתמש מנהל, אחרת שגיאת 403.
    """

    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):
        claims = get_jwt()
        user_role = claims.get('role')

        if user_role != 'Admin':
            return jsonify({'message': 'גישה חסומה: נדרשת הרשאת מנהל'}), 403
        return f(*args, **kwargs)

    return decorated_function

#הרשאת העלאה
def uploader_required(f):
    """
    דקורטור המוודא שלמשתמש יש הרשאת העלאה (Uploader או Admin).

    Args:
        f: הפונקציה המוגנת.

    Returns:
        function: הפונקציה המקורית אם למשתמש יש הרשאה, אחרת שגיאת 403.
    """

    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):

        claims = get_jwt()
        user_role = claims.get('role')

        # בדיקה אם המשתמש הוא Reader (אין לו הרשאות העלאה)
        if user_role == 'Reader':
            return jsonify({'message': 'אין לך הרשאה להעלות מתכונים'}), 403

        return f(*args, **kwargs)

    return decorated_function