import os, uuid
from flask import Blueprint, request, jsonify, current_app, send_from_directory
from project_app.__init__ import db
from project_app.models import Recipe
from flask_jwt_extended import jwt_required
from PIL import Image, ImageFilter

media_bp = Blueprint('media', __name__)

#מעבירה קובץ תמונה מניתוב בשרת ללקוח
@media_bp.route('/get_image/<path:filename>', methods=['GET'])
def get_image(filename):
    """
    מגישה קובץ תמונה מהשרת לדפדפן.

    Args:
        filename (str): הנתיב היחסי של הקובץ בתוך תיקיית ה-uploads.

    Returns: הקובץ עצמו (file stream).
    """
    uploads_dir = os.path.join(current_app.root_path, 'static','uploads')
    # send_from_directory שולח את הקובץ הפיזי מהתיקייה לדפדפן
    return send_from_directory(uploads_dir, filename)

#רשימת הסיומות התקינות
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

#בדיקת תקינות התמונה
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

#העלאת תמונה
@media_bp.route('/recipes/<int:recipe_id>/upload_image', methods=['POST'])
@jwt_required()
def upload_image(recipe_id):
    try:
        if 'image' not in request.files:
            return jsonify({'message': 'לא נשלחה תמונה'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'message': 'לא נבחר קובץ'}), 400

        if not allowed_file(file.filename):
            return jsonify({'message': 'סוג קובץ לא מורשה'}), 400

        recipe = Recipe.query.get_or_404(recipe_id)

        # יצירת שם קובץ ייחודי ותיקייה למתכון
        unique_id = uuid.uuid4().hex
        recipe_dir = os.path.join(current_app.root_path, 'static','uploads', f'recipe_{recipe_id}')

        if not os.path.exists(recipe_dir):
            os.makedirs(recipe_dir)

        # שמירת התמונה המקורית
        original_path = os.path.join(recipe_dir, f"{unique_id}_original.jpg")
        file.save(original_path)

        #יצירת 3 ווריאציות באמצעות Pillow
        img = Image.open(original_path)
        if img.mode in ("RGBA", "P"):  # כדי שהווריאציות יעבדו בטוח- המרה ל-RGB כדי לאפשר שמירה כ-JPG
            img = img.convert("RGB")

        variations = []

        # ווריאציה 1: שחור-לבן
        #שינוי שם התמונה החדשה
        bw_filename = f"{unique_id}_bw.jpg"
        #שמירה כקובץ נפרד בתקייה
        img.convert('L').save(os.path.join(recipe_dir, bw_filename))
        #הוספת הנתיב היחסי של התמונה החדשה לרשימה שלנו
        variations.append(f"recipe_{recipe_id}/{bw_filename}")

        # ווריאציה 2: סיבוב 90 מעלות
        rotated_filename = f"{unique_id}_rotated.jpg"
        img.rotate(90).save(os.path.join(recipe_dir, rotated_filename))
        variations.append(f"recipe_{recipe_id}/{rotated_filename}")

        # ווריאציה 3: מטושטש (Blur)
        blur_filename = f"{unique_id}_blur.jpg"
        #הפעלת פילטר של טשטוש על התמונה
        strong_blur = img.filter(ImageFilter.GaussianBlur(radius=20))
        # שמירת התמונה המטושטשת
        strong_blur.save(os.path.join(recipe_dir, blur_filename))
        variations.append(f"recipe_{recipe_id}/{blur_filename}")

        # עדכון מסד הנתונים
        recipe.image_path = f"recipe_{recipe_id}/{unique_id}_original.jpg"
        recipe.set_variations(variations)  # שימוש במתודה שב Models לשמירת JSON
        db.session.commit()

        return jsonify({
            'message': 'התמונה והווריאציות נוצרו בהצלחה',
            'original': recipe.image_path,
            'variations': variations
        }), 200
    except Exception as e:
        db.session.rollback()  #    ביטול פעולות ב-DB אם השמירה נכשלה
        print(f"Error in upload_image: {e}")
        return jsonify({'message': 'קרתה תקלה בעיבוד התמונה'}), 500