"""用本机 Python 运行学生写的代码（子进程，带超时）。"""
import os
import subprocess
import sys


def python_exe():
    exe = sys.executable
    if exe.lower().endswith("pythonw.exe"):
        alt = exe[: -len("pythonw.exe")] + "python.exe"
        if os.path.exists(alt):
            return alt
    return exe


def run_python(code, stdin_text="", timeout=8.0):
    """返回 {'ok', 'out', 'err', 'returncode'}。超时/启动失败不抛异常。"""
    try:
        p = subprocess.run(
            [python_exe(), "-I", "-c", code],
            input=str(stdin_text or ""),
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return {"ok": p.returncode == 0, "out": p.stdout, "err": p.stderr, "returncode": p.returncode}
    except subprocess.TimeoutExpired:
        return {"ok": False, "out": "", "err": "运行超时（超过 %s 秒）" % timeout, "returncode": None}
    except OSError as e:
        return {"ok": False, "out": "", "err": "启动 Python 失败：%s" % e, "returncode": None}
