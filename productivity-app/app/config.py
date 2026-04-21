import os

class Config:
    # SQLite database
    SQLALCHEMY_DATABASE_URI = "sqlite:///app.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Secret keys
    SECRET_KEY = "super-secret-key"
    JWT_SECRET_KEY = "jwt-secret-string"