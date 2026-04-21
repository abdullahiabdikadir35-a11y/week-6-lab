from app import create_app, db
from app.models import User, Note
from faker import Faker

app = create_app()
fake = Faker()

with app.app_context():
    # clear database
    Note.query.delete()
    User.query.delete()

    # create users
    users = []
    for i in range(3):
        user = User(username=f"user{i}")
        user.set_password("password")
        db.session.add(user)
        users.append(user)

    db.session.commit()

    # create notes
    for user in users:
        for _ in range(5):
            note = Note(
                title=fake.word(),
                content=fake.sentence(),
                user_id=user.id
            )
            db.session.add(note)

    db.session.commit()

    print("Database seeded!")