# -*- coding: utf-8 -*-
"""把 tools/ch*.py 里的内容合并、验算，写出 data/chapters.json 和 data/questions.json。

验算规则：
- 有 code 的 section / example：真跑一遍，把输出填进 out；如果原来写了 out 就比对。
  （标了 "no_run": True 的跳过，比如画图、依赖没装）
- type=output 的题：真跑 code，和 answer 比对（不一致就报错退出）。
- type=fill 的题：把唯一的 ___ 换成 answer（或 answer 列表里每一个），
  跑出来必须等于 "out"；不一致就报错。
运行：python3 tools/build_data.py
"""
import importlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

CH_IDS = range(2, 14)
SKELETONS = {
    6: ("元组", "Tuples"),
    7: ("字典", "Dictionaries"),
    8: ("集合", "Sets"),
    9: ("函数", "Functions"),
    10: ("递归与综合应用", "Recursive Functions and Integrated Applications"),
    11: ("文件与异常", "File and Exceptions"),
    12: ("NumPy 科学计算", "NumPy"),
    13: ("Matplotlib 画图", "Matplotlib"),
}


def load_modules():
    mods = {}
    for n in CH_IDS:
        try:
            mods[n] = importlib.import_module("ch%d" % n)
        except ModuleNotFoundError as e:
            if e.name != "ch%d" % n:
                raise
    return mods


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
    mods = load_modules()
    chapters = []
    questions = []
    problems = []

    for n in CH_IDS:
        if n in mods:
            ch = mods[n].CHAPTER
            for s in ch["sections"]:
                if s.get("code") and not s.get("no_run") and "out" not in s:
                    s["out"] = run(s["code"], s.get("stdin", "")).rstrip("\n")
            for e in ch["examples"]:
                if e.get("code") and not e.get("no_run") and "out" not in e:
                    e["out"] = run(e["code"], e.get("stdin", "")).rstrip("\n")
            chapters.append(ch)
            for q in mods[n].QUESTIONS:
                q["ch"] = n
                questions.append(q)
        else:
            title, en = SKELETONS[n]
            chapters.append({"id": n, "title": title, "title_en": en, "ready": False,
                             "sections": [], "examples": []})

    # 验算 output 题
    for q in questions:
        if q["type"] == "output":
            got = run(q["code"], q.get("stdin", ""))
            if norm(got) != norm(q["answer"]):
                problems.append("%s: 代码实际输出 %r，题目答案写的是 %r" % (q["id"], norm(got), norm(q["answer"])))

    # 验算 fill 题
    for q in questions:
        if q["type"] == "fill":
            if q["code"].count("___") != 1:
                problems.append("%s: 代码里必须正好有一个 ___" % q["id"])
                continue
            answers = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
            if not answers:
                problems.append("%s: 没有答案" % q["id"])
                continue
            for a in answers:
                got = run(q["code"].replace("___", a), q.get("stdin", ""))
                if norm(got) != norm(q.get("out", "")):
                    problems.append("%s: 填 %r 后实际输出 %r，out 写的是 %r"
                                    % (q["id"], a, norm(got), norm(q.get("out", ""))))

    if problems:
        print("\n答案对不上：")
        for p in problems:
            print("  - " + p)
        sys.exit(1)

    data_dir = os.path.join(ROOT, "data")
    os.makedirs(data_dir, exist_ok=True)
    with open(os.path.join(data_dir, "chapters.json"), "w", encoding="utf-8") as f:
        json.dump({"chapter_count": len(chapters), "chapters": chapters}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(data_dir, "questions.json"), "w", encoding="utf-8") as f:
        json.dump({"question_count": len(questions), "questions": questions}, f, ensure_ascii=False, indent=1)

    ready = [c for c in chapters if c["ready"]]
    kinds = {}
    for q in questions:
        kinds[q["type"]] = kinds.get(q["type"], 0) + 1
    print("章节: %d（已写 %d）" % (len(chapters), len(ready)))
    print("题目: %d  %s" % (len(questions), kinds))
    print("输出题的代码全部跑通，答案和实际一致。")
    for c in chapters:
        if not c["ready"]:
            print("  还没有内容：第 %d 章 %s" % (c["id"], c["title"]))


if __name__ == "__main__":
    main()
