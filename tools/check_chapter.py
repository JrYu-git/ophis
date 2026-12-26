# -*- coding: utf-8 -*-
"""只校验某一章的 tools/chN.py（不写 data/）：python3 tools/check_chapter.py 6

会检查：output 题、fill 题、以及没标 no_run 的 section/example 的输出是否和 out 一致。
"""
import importlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def run(code, stdin_text=""):
    p = subprocess.run([sys.executable, "-c", code], input=str(stdin_text or ""),
                       capture_output=True, text=True, timeout=20, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        raise RuntimeError("运行失败: " + p.stderr[-400:])
    return p.stdout


def norm(s):
    lines = str(s).replace("\r\n", "\n").split("\n")
    lines = [l.rstrip() for l in lines]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def main():
    n = int(sys.argv[1])
    mod = importlib.import_module("ch%d" % n)
    ch = mod.CHAPTER
    problems = []

    for kind, items in (("section", ch.get("sections", [])), ("example", ch.get("examples", []))):
        for i, item in enumerate(items, 1):
            if not item.get("code") or item.get("no_run"):
                continue
            try:
                got = run(item["code"], item.get("stdin", ""))
            except Exception as e:
                problems.append("%s %d: %s" % (kind, i, e))
                continue
            if "out" in item and norm(got) != norm(item["out"]):
                problems.append("%s %d: 实际输出 %r，out 写的是 %r" % (kind, i, norm(got), norm(item["out"])))

    kinds = {}
    for q in mod.QUESTIONS:
        kinds[q["type"]] = kinds.get(q["type"], 0) + 1
        if q["type"] == "choice":
            if len(q["options"]) != 4 or not (0 <= q["answer"] < 4):
                problems.append("%s: 选项/答案下标不对" % q["id"])
        elif q["type"] == "output":
            try:
                got = run(q["code"], q.get("stdin", ""))
            except Exception as e:
                problems.append("%s: %s" % (q["id"], e))
                continue
            if norm(got) != norm(q["answer"]):
                problems.append("%s: 实际输出 %r，答案 %r" % (q["id"], norm(got), norm(q["answer"])))
        elif q["type"] == "fill":
            if q["code"].count("___") != 1:
                problems.append("%s: 代码里必须正好有一个 ___" % q["id"])
                continue
            answers = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
            for a in answers:
                try:
                    got = run(q["code"].replace("___", a), q.get("stdin", ""))
                except Exception as e:
                    problems.append("%s (%r): %s" % (q["id"], a, e))
                    continue
                if norm(got) != norm(q.get("out", "")):
                    problems.append("%s: 填 %r 后实际输出 %r，out 写的是 %r"
                                    % (q["id"], a, norm(got), norm(q.get("out", ""))))
        else:
            problems.append("%s: 未知题型 %r" % (q["id"], q["type"]))

    print("第 %d 章：%d 题  %s" % (n, len(mod.QUESTIONS), kinds))
    if problems:
        print("发现 %d 个问题：" % len(problems))
        for p in problems:
            print("  - " + p)
        sys.exit(1)
    print("通过")


if __name__ == "__main__":
    main()
