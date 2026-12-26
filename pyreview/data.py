"""读取 data/ 下的 JSON 数据。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def _load(name):
    with open(DATA_DIR / name, encoding="utf-8") as f:
        return json.load(f)


def load_chapters():
    return _load("chapters.json")["chapters"]


def load_questions():
    return _load("questions.json")["questions"]
