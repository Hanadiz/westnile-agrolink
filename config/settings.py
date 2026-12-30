import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Encapsulates all application configuration in one class."""

    SECRET_KEY = os.getenv("SECRET_KEY", "westnile-agrolink-default")
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DB_PATH = os.path.join(BASE_DIR, "..", "database", "agrolink.db")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI", f"sqlite:///{DB_PATH}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    AT_USERNAME = os.getenv("AT_USERNAME", "sandbox")
    AT_API_KEY = os.getenv("AT_API_KEY", "")