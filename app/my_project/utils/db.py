import mysql.connector
import yaml
import os

_config = None

def load_config():
    global _config
    if _config is None:
        # .../music_api/app/my_project/utils/db.py -> піднімаємось до /app
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        config_path = os.path.join(base_dir, "config", "app.yml")
        with open(config_path, "r", encoding="utf-8") as f:
            _config = yaml.safe_load(f)
    return _config

def get_connection():
    cfg = load_config()["mysql"]
    conn = mysql.connector.connect(
        host=cfg["host"],
        user=cfg["user"],
        password=cfg["password"],
        database=cfg["database"],
        autocommit=False
    )
    return conn
