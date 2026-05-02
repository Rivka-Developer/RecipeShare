import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta

# יצירת המופעים של הרכיבים מחוץ לפונקציה כדי שיהיו נגישים לשאר חלקי האפליקציה
db = SQLAlchemy()
login_manager = LoginManager()
jwt = JWTManager()


def create_app():
    """
    פונקציית המפעל (Factory Pattern) לייצור והגדרת מופע האפליקציה של Flask.

    Returns:
        Flask: מופע האפליקציה מוגדר ומוכן להרצה.
    """
    app = Flask(__name__)

    # --- הגדרות CORS ---
    # מאפשר ל-Frontend (Angular/React) בכתובת localhost:4200 לתקשר עם השרת
    CORS(app,
         supports_credentials=True,
         resources={r"/*": {"origins": "http://localhost:4200"}},
         allow_headers=["Content-Type", "Authorization"],
         methods=["GET", "POST", "DELETE", "OPTIONS", "PUT"])

    # --- הגדרות מסד נתונים ונתיבים ---
    basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    db_path = os.path.join(basedir, 'instance', 'site.db')

    # הגדרות אבטחה (מומלץ להעביר ל-Environment Variables בסביבת ייצור)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'your-secret-key-change-in-production'
    #הגדרות מסד הנתונים (SQLAlchemy)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # ✅ הגדרות JWT
    app.config['JWT_SECRET_KEY'] = 'jwt-secret-key-change-in-production'
    app.config['JWT_TOKEN_LOCATION'] = ['headers']
    app.config['JWT_HEADER_NAME'] = 'Authorization'
    app.config['JWT_HEADER_TYPE'] = 'Bearer'
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] =timedelta(hours=1) # הטוקן יפוג אחרי שעה

    # --- אתחול הרכיבים עם האפליקציה ---
    db.init_app(app)
    login_manager.init_app(app)
    jwt.init_app(app)

    # --- רישום הבלופרינטים (Blueprints) ---
    # הייבוא מתבצע בתוך הפונקציה כדי למנוע "ייבוא מעגלי" (Circular Import)
    from .routes.auth import auth_bp
    from .routes.recipes import recipes_bp
    from .routes.admin import admin_bp
    from .routes.media import media_bp
    from .routes.errors import errors_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(recipes_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(media_bp)
    app.register_blueprint(errors_bp)

    # --- יצירת הטבלאות במידה ואינן קיימות ---
    with app.app_context():
        # מייבאים את המודלים כדי ש-SQLAlchemy יכיר אותם לפני יצירת הטבלאות
        from . import models
        db.create_all()

    return app