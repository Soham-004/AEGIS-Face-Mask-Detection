import os


BASE_DIR = os.path.abspath(
    os.path.dirname(__file__)
)


class Config:

    # -----------------------------
    # Flask Configuration
    # -----------------------------

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "aegis-secret-key"
    )

    DEBUG = True


    # -----------------------------
    # Database
    # -----------------------------

    DATABASE_PATH = os.path.join(
        BASE_DIR,
        "instance",
        "detection.db"
    )


    # -----------------------------
    # AI Model
    # -----------------------------

    MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "best.pt"
)

    LABEL_PATH = os.path.join(
        BASE_DIR,
        "models",
        "labels.txt"
    )


    # -----------------------------
    # Logging
    # -----------------------------

    LOG_PATH = os.path.join(
        BASE_DIR,
        "logs",
        "system.log"
    )


    # -----------------------------
    # File Storage
    # -----------------------------

    UPLOAD_FOLDER = os.path.join(
        BASE_DIR,
        "static",
        "uploads"
    )


    OUTPUT_FOLDER = os.path.join(
        BASE_DIR,
        "static",
        "outputs"
    )


    SNAPSHOT_FOLDER = os.path.join(
        BASE_DIR,
        "static",
        "snapshots"
    )