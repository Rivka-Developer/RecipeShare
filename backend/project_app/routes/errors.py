from flask import Blueprint, jsonify

#טיפול בשגיאות- כך שיתאפשר שליחת שגיאה מסודרת וברורה לצד לקוח
errors_bp = Blueprint('errors', __name__)

@errors_bp.app_errorhandler(404)
def handle_404(error):
    return jsonify({
        'error': 'Not Found',
        'message': 'הדף או המתכון שחיפשת לא קיימים במערכת',
        'status': 404
    }), 404

@errors_bp.app_errorhandler(403)
def handle_403(error):
    return jsonify({
        'error': 'Forbidden',
        'message': 'אין לך הרשאות מתאימות לביצוע פעולה זו',
        'status': 403
    }), 403

@errors_bp.app_errorhandler(500)
def handle_500(error):
    return jsonify({
        'error': 'Internal Server Error',
        'message': 'קרתה תקלה פנימית בשרת. אנחנו מטפלים בזה!',
        'status': 500
    }), 500

@errors_bp.app_errorhandler(405)
def handle_405(error):
    return jsonify({'error': 'Method Not Allowed', 'status': 405}), 405