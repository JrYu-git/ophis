"""进度存档：一个 JSON 文件，默认放在用户主目录。"""
import json
import os
import time
from pathlib import Path


def default_path():
    env = os.environ.get("PYREVIEW_PROGRESS")
    if env:
        return Path(env)
    return Path.home() / ".python-review" / "progress.json"


class Progress:
    def __init__(self, path=None):
        self.path = Path(path) if path else default_path()
        self.data = {"version": 1, "answers": {}}
        self.load()

    def load(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and isinstance(data.get("answers"), dict):
                self.data = data
        except (OSError, ValueError):
            pass  # 没有存档或坏了：从空开始

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.path)

    def record(self, qid, ok, given=None):
        self.data["answers"][qid] = {
            "ok": bool(ok),
            "given": given,
            "t": int(time.time()),
        }
        self.save()

    def answers(self):
        return self.data["answers"]

    def wrong_ids(self):
        return [qid for qid, rec in self.data["answers"].items() if not rec.get("ok")]
