from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from .models import Note
from . import db
from .auth import register_auth_routes

def register_routes(app):

    register_auth_routes(app)

    # ---------------- GET NOTES (PAGINATION) ----------------
    @app.route('/notes', methods=['GET'])
    @jwt_required()
    def get_notes():
        user_id = get_jwt_identity()

        page = int(request.args.get('page', 1))
        per_page = 5

        notes = Note.query.filter_by(user_id=user_id)\
            .paginate(page=page, per_page=per_page, error_out=False)

        results = []
        for note in notes.items:
            results.append({
                "id": note.id,
                "title": note.title,
                "content": note.content
            })

        return {
            "notes": results,
            "total": notes.total,
            "pages": notes.pages,
            "current_page": notes.page
        }, 200

    # ---------------- CREATE NOTE ----------------
    @app.route('/notes', methods=['POST'])
    @jwt_required()
    def create_note():
        user_id = get_jwt_identity()
        data = request.get_json()

        note = Note(
            title=data['title'],
            content=data['content'],
            user_id=user_id
        )

        db.session.add(note)
        db.session.commit()

        return {"message": "Note created"}, 201

    # ---------------- UPDATE NOTE ----------------
    @app.route('/notes/<int:id>', methods=['PATCH'])
    @jwt_required()
    def update_note(id):
        user_id = get_jwt_identity()

        note = Note.query.get(id)

        if not note or note.user_id != user_id:
            return {"error": "Unauthorized"}, 403

        data = request.get_json()

        note.title = data.get('title', note.title)
        note.content = data.get('content', note.content)

        db.session.commit()

        return {"message": "Note updated"}, 200

    # ---------------- DELETE NOTE ----------------
    @app.route('/notes/<int:id>', methods=['DELETE'])
    @jwt_required()
    def delete_note(id):
        user_id = get_jwt_identity()

        note = Note.query.get(id)

        if not note or note.user_id != user_id:
            return {"error": "Unauthorized"}, 403

        db.session.delete(note)
        db.session.commit()

        return {"message": "Note deleted"}, 200