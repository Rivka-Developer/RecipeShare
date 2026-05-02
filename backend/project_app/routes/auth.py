from flask import Blueprint, request, jsonify
from project_app.__init__ import db
from project_app.models import User
from project_app.schemas import RegisterSchema
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from marshmallow import ValidationError

auth_bp = Blueprint('auth', __name__)
register_schema = RegisterSchema()

#הרשמה
@auth_bp.route('/register', methods=['POST'])
def register():
    """
    רושמת משתמש חדש במערכת.

    Input (JSON): username, email, password.
    Returns: הודעת הצלחה או הודעת שגיאה אם המייל כבר קיים.
    """
    try:
        #בדיקת הנתונים ע"י סכמה של בדיקות תקינות לקלטי הרשמה
        data = register_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({'message': 'נתונים לא תקינים', 'errors': err.messages}), 400

    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'המייל הזה כבר קיים במערכת'}), 409

    new_user = User(username=data['username'], email=data['email'], role='Reader')
    #בצפנת הסיסמא ע"י שימוש מModels
    new_user.set_password(data['password'])
    new_user.save()

    return jsonify({'message': 'המשתמש נרשם בהצלחה!'}), 201

#כניסה
@auth_bp.route('/login', methods=['POST'])
def login():
    """
    מבצעת התחברות למערכת ומנפיקה JWT Access Token.

    Input (JSON): email, password.
    Returns: JSON הכולל את הטוקן, תפקיד המשתמש ופרטיו.
    """
    data = request.get_json()
    user = User.query.filter_by(email=data.get('email')).first()
    #בדיקה שהמשתמש קיים ושהסיסמא נכונה
    if user and user.check_password(data.get('password')):
        #יצירת הטוקן עם סוג משתמש ושם
        access_token = create_access_token(
            identity=str(user.id),
            additional_claims={'role': user.role, 'username': user.username}
        )
        return jsonify({
            'access_token': access_token,
            'role': user.role,
            'user_id': user.id,
            'username': user.username
        }), 200

    return jsonify({'message': 'שם משתמש או סיסמה שגויים'}), 401

#התנתקות
@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    """
    מנתקת משתמש מהמערכת (פעולה בצד הלקוח, בשרת מחזירה הודעת אישור).
    """
    return jsonify({'message': 'התנתקת בהצלחה'}), 200

#הגשת בקשה להפוך למשתמש תוכן
@auth_bp.route('/request_uploader', methods=['POST'])
@jwt_required()
def request_uploader():
    """
    מאפשרת למשתמש מחובר לבקש מהמנהל הרשאת העלאת מתכונים.
    """
    try:
        # שליפת ה-ID מהטוקן ומציאת המשתמש במסד הנתונים
        current_user_id = get_jwt_identity()
        user = db.session.get(User, int(current_user_id))

        if not user:
            return jsonify({'message': 'משתמש לא נמצא'}), 404

        # בדיקה אם המשתמש כבר בעל הרשאות או כבר שלח בקשה
        if user.role in ['Uploader', 'Admin']:
            return jsonify({'message': 'כבר יש לך הרשאות העלאה'}), 400

        if user.has_requested_uploader:
            return jsonify({'message': 'הבקשה שלך כבר ממתינה לאישור המנהל'}), 400

        # עדכון הבקשה
        user.has_requested_uploader = True
        db.session.commit()
        return jsonify({'message': 'הבקשה נשלחה למנהל המערכת בהצלחה'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'קרתה תקלה בשליחת הבקשה'}), 500

#הפיכת משתמש למנהל רק לצורך בדיקות
@auth_bp.route('/make_me_admin', methods=['POST'])
@jwt_required()
def make_me_admin():
    """
    מעלה את דרגת המשתמש הנוכחי ל-Admin (לצורכי בדיקות).

    Returns: הודעה עם שם המשתמש ששונו הרשאותיו.
    """
    try:
        current_user_id = get_jwt_identity()
        user = db.session.get(User, int(current_user_id))

        if user:
            user.role = 'Admin'
            db.session.commit()
            return jsonify({'message': f'המשתמש {user.username} הוא עכשיו מנהל!'}), 200

        return jsonify({'message': 'משתמש לא נמצא'}), 404
    except Exception as e:
            db.session.rollback()
            return jsonify({'message': 'תקלה בעדכון הרשאות מנהל'}), 500