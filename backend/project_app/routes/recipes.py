from flask import Blueprint, request, jsonify
from sqlalchemy import func
from sqlalchemy.orm import joinedload
from project_app.__init__ import db
from project_app.models import Recipe, IngredientEntry, Rating
from project_app.schemas import RecipeSchema, RatingSchema
from project_app.utils.decorators import uploader_required
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError

recipes_bp = Blueprint('recipes', __name__)
recipe_schema = RecipeSchema()
rating_schema = RatingSchema()

# פונקציית עזר להגדרת רמת התאמת מתכון למרכיבים
def get_match_level(score):
    """
    מתרגמת ציון מספרי לרמת התאמה טקסטואלית בעברית.

    Args:
        score (float): ציון ההתאמה (0-100).

    Returns:
        str: תיאור רמת ההתאמה.
    """
    if score >= 90:
        return "התאמה מושלמת"
    elif score >= 70:
        return "התאמה מעולה"
    elif score >= 50:
        return "התאמה טובה"
    elif score >= 30:
        return "התאמה סבירה"
    return "התאמה חלקית"

#הוספת מתכון
@recipes_bp.route('/recipes', methods=['POST'])
@uploader_required
def add_recipe():
    """
    יוצרת מתכון חדש במערכת.

    Input (JSON): כותרת, הוראות, סוג ורשימת רכיבים.
    Returns: JSON עם הודעת הצלחה ומזהה המתכון שנוצר.
    """
    #בדיקות תקינות כל השדות כולל הרכיבים ע"י סכמת מתכון
    try:
        data = recipe_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({'message': 'שגיאה בנתוני המתכון', 'errors': err.messages}), 400

    current_user_id = int(get_jwt_identity())
    try:
        new_recipe = Recipe(title=data['title'], instructions=data['instructions'], type=data['type'],
                            user_id=current_user_id)
        db.session.add(new_recipe)
        #  אל תשמור סופית עדיין, אבל תכין לי מספר ID למתכון הזה לצורך שמירת הרכיבים
        db.session.flush()

        for item in data['ingredients']:
            db.session.add(
                IngredientEntry(recipe_id=new_recipe.id, product=item['product'], amount=item['amount'], unit=item['unit']))

        db.session.commit()
        return jsonify({'message': 'המתכון נוסף בהצלחה!', 'recipe_id': new_recipe.id}), 201

    except Exception as e:
        db.session.rollback()
        print(f"Database error: {e}")
        return jsonify({'message': 'קרתה תקלה בשמירת המתכון במסד הנתונים'}), 500

#גלריה- שליפת כל המתכונים
@recipes_bp.route('/all_recipes', methods=['GET'])
def get_all_recipes():
    """
    שולפת רשימת מתכונים עם אפשרות לסינון, מיון וחלוקה לעמודים (Pagination).

    Args (Query Params):
        page (int): מספר העמוד.
        min_rating (float): ציון מינימלי לסינון.
        sort_by (str): שיטת מיון (newest/top_rated).

    Returns: רשימת מתכונים ומידע על דפדוף.
    """
    try:
        page = request.args.get('page', 1, type=int)
        min_rating = request.args.get('min_rating', 0, type=float)
        sort_by = request.args.get('sort_by', 'newest')
        recipe_type = request.args.get('type')

        query = db.session.query(Recipe).outerjoin(Rating).group_by(Recipe.id)

        if recipe_type and recipe_type in ['Meat', 'Dairy', 'Parve']:
            query = query.filter(Recipe.type == recipe_type)

        if min_rating > 0:
            query = query.having(func.avg(Rating.score) >= min_rating)

        if sort_by == 'top_rated':
            #מיון לפי דרוג
            query = query.order_by(func.avg(Rating.score).desc())
        else:
            #ברירת מחדל: מתכונים חדשים לפני ישנים
            query = query.order_by(Recipe.id.desc())
        #paginate-חיתוך חכם של השרת -12 בעמוד
        pagination = query.paginate(page=page, per_page=12, error_out=False)

        output = [{
            'id': r.id, 'title': r.title, 'type': r.type,
            'average_rating': r.average_rating, 'ratings_count': r.ratings_count,
            'main_image': f'/get_image/{r.image_path}' if r.image_path else None,
            'variations': r.get_variations(),
            'author': r.author.username if r.author else "Unknown"
        } for r in pagination.items]

        #החזרת רשימת אובייקטים של המתכונים בעמוד הנוכחי, מספר העמודים במערכת, מספר העמוד הנוכחי
        return jsonify({'recipes': output, 'total_pages': pagination.pages, 'current_page': pagination.page}), 200
    except Exception as e:
        print(f"Pagination error: {e}")
        return jsonify({'message': 'שגיאה בשליפת רשימת המתכונים'}), 500

#שליפת מתכון
@recipes_bp.route('/recipes/<int:recipe_id>', methods=['GET'])
def get_recipe(recipe_id):
    """
    שולפת מידע מלא על מתכון ספציפי כולל רכיבים וביקורות אחרונות.

    Args:
        recipe_id (int): מזהה המתכון.

    Returns: אובייקט JSON עם כל פרטי המתכון.
    """
    recipe = Recipe.query.get_or_404(recipe_id)
    #5 הביקורות האחרונות
    ratings_query = (recipe.ratings.options(joinedload(Rating.user))
                     .order_by(Rating.id.desc()).limit(5).all())

    reviews = []
    for r in ratings_query:
        # בדיקה שהמשתמש קיים לפני גישה לשם המשתמש שלו
        username = r.user.username if r.user else "משתמש לא ידוע"
        reviews.append({
            'username': username,
            'score': r.score,
            'comment': r.comment
        })
    return jsonify({
        'id': recipe.id, 'title': recipe.title, 'instructions': recipe.instructions, 'type': recipe.type,
        'average_rating': recipe.average_rating, 'ratings_count': recipe.ratings_count, 'reviews': reviews,
        'ingredients': [{'product': i.product, 'amount': i.amount, 'unit': i.unit} for i in recipe.ingredients],
        'main_image': f'/get_image/{recipe.image_path}' if recipe.image_path else None,
        'variations': recipe.get_variations(),
        'author': recipe.author.username
    }), 200

#דרוג מתכון
@recipes_bp.route('/recipes/<int:recipe_id>/rate', methods=['POST'])
@jwt_required()
def rate_recipe(recipe_id):
    """
    מאפשרת למשתמש מחובר לדרג מתכון או לעדכן דירוג קיים.

    Args:
        recipe_id (int): מזהה המתכון.
    Input (JSON): score (1-5) ו-comment (אופציונלי).

    Returns: הודעת אישור וממוצע הדירוגים המעודכן.
    """
    recipe = Recipe.query.get_or_404(recipe_id)
    try:
        data = rating_schema.load(request.get_json())
    except ValidationError as err:
        return jsonify(err.messages), 400
    try:
        current_user_id = int(get_jwt_identity())
        existing_rating = Rating.query.filter_by(user_id=current_user_id, recipe_id=recipe_id).first()

        if existing_rating:
            existing_rating.score = data['score']
            existing_rating.comment = data.get('comment')
        else:
            db.session.add(
                Rating(user_id=current_user_id, recipe_id=recipe_id, score=data['score'], comment=data.get('comment')))

        db.session.commit()
        return jsonify({'message': 'הדירוג נשמר', 'average_rating': recipe.average_rating}), 200
    except Exception as e:
        db.session.rollback()
        print(f"Error saving rating: {e}")
        return jsonify({'message': 'קרתה תקלה בשמירת הדירוג'}), 500

#חיפוש חכם
@recipes_bp.route('/search_by_ingredients', methods=['POST'])
def search_by_ingredients():
    """
    מבצעת חיפוש מתכונים לפי רכיבים שהמשתמש הזין.

    Input (JSON): רשימת רכיבים (strings).
    Returns: רשימת מתכונים ממוינת לפי אחוזי התאמה ופירוט רכיבים חסרים.
    """
    try:
        data = request.get_json()
        user_ings = set(ing.strip().lower() for ing in data.get('ingredients', []))
        if not user_ings: return jsonify({'message': 'לא הוזנו רכיבים'}), 400

        # שאילתה שמביאה רק מתכונים שיש להם לפחות רכיב אחד תואם
        matching_recipes = db.session.query(Recipe).join(IngredientEntry).filter(
            func.lower(IngredientEntry.product).in_(user_ings)
        ).options(joinedload(Recipe.ingredients)).distinct().all()

        results = []
        for recipe in matching_recipes:
            recipe_ings = {ing.product.strip().lower(): ing.product for ing in recipe.ingredients}
            #כמות הרכיבים התואמים
            common = user_ings & set(recipe_ings.keys())
            score = (len(common) / len(recipe_ings)) * 100 if recipe_ings else -1
            if score >= 20:
                results.append({
                    'id': recipe.id, 'title': recipe.title, 'score': round(score, 2),
                    'score_display': f"{round(score)}%", 'match_level': get_match_level(score),
                    'missing_ingredients': [recipe_ings[ing] for ing in (set(recipe_ings.keys()) - user_ings)],
                    'main_image': f'/get_image/{recipe.image_path}' if recipe.image_path else None,
                    'variations': recipe.get_variations()
                })
        #מיון לפי אחוזי התאמה
        results.sort(key=lambda x: x['score'], reverse=True)
        #החזרת התוצאות ומידע עליהן
        return jsonify({'results': results, 'summary': {'total_results': len(results),
                                                        'best_match_score': results[0]['score'] if results else 0}}), 200
    except Exception as e:
        print(f"Search error: {e}")
        return jsonify({'message': 'קרתה תקלה בביצוע החיפוש'}), 500