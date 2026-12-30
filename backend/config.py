import os


def _normalize_database_url(raw_url: str | None) -> str:
    if not raw_url:
        return f"sqlite:///{os.path.join(os.path.dirname(__file__), 'dropzone.db')}"

    url = raw_url.strip()
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+psycopg://", 1)
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


def _parse_cors_origins(raw_origins: str | None):
    if not raw_origins or raw_origins.strip() == "*":
        return "*"
    origins = [origin.strip().rstrip("/") for origin in raw_origins.split(",") if origin.strip()]
    return origins or "*"


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dropzone-secret-key-2026")
    SQLALCHEMY_DATABASE_URI = _normalize_database_url(os.getenv("DATABASE_URL"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}
    CORS_ORIGINS = _parse_cors_origins(os.getenv("CORS_ORIGINS"))
    UPLOAD_FOLDER = os.getenv(
        "UPLOAD_FOLDER",
        os.path.join(os.path.dirname(__file__), "uploads"),
    )
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100 MB max file upload
