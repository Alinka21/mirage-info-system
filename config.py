import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # [AI-assisted] Секреты вынесены из кода в переменные окружения
    # при подготовке к защите (ранее были захардкожены).
    # Значения по умолчанию — только для локальной разработки.
    # В боевом окружении переменные задаются через .env / переменные среды
    # и не попадают в репозиторий (см. .gitignore).
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "database", "database.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    ADMIN_LOGIN = os.environ.get("ADMIN_LOGIN", "admin")

    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "change-me")
