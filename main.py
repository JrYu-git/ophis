#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ophis · Python 复习 —— 章节要点 / 刷题 / 模拟机考 / 试跑 / 错题本。

只用 Python 标准库（tkinter）。Python 3.9+ 可运行；用本机 Python 跑「试跑」和判题。
"""
import datetime
import os
import platform
import random
import sys
import time
import tkinter as tk
from tkinter import ttk, messagebox

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from pyreview import __version__                     # noqa: E402
from pyreview.data import load_chapters, load_questions  # noqa: E402
from pyreview.progress import Progress                # noqa: E402
from pyreview.quiz import check, tag_stats            # noqa: E402
from pyreview.runner import run_python                # noqa: E402

if platform.system() == "Windows":
    UI_FONT = ("Microsoft YaHei UI", 10)
    UI_FONT_BOLD = ("Microsoft YaHei UI", 11, "bold")
    UI_TITLE = ("Microsoft YaHei UI", 14, "bold")
    CODE_FONT = ("Consolas", 11)
else:
    UI_FONT = ("PingFang SC", 13)
    UI_FONT_BOLD = ("PingFang SC", 14, "bold")
    UI_TITLE = ("PingFang SC", 18, "bold")
    CODE_FONT = ("Menlo", 13)

TYPE_NAMES = {"choice": "选择题", "output": "读代码写输出", "fill": "代码填空"}
MODE_NAMES = {"random": "随机卷", "fixed": "固定期末卷", "wrong": "错题卷"}


def fmt_secs(sec):
    sec = max(0, int(sec))
    return "%d:%02d" % (sec // 60, sec % 60)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ophis · Python 复习  v%s" % __version__)
        self.geometry("1100x760")
        self.minsize(880, 620)
        self.chapters = load_chapters()
        self.questions = load_questions()
        self.by_id = {q["id"]: q for q in self.questions}
        self.progress = Progress()
        self.chapter_index = 0
        self.q_index = 0
        self.daily = None
        self.exam = None
        self.exam_result = None
        self._quiz_form = None
        self._exam_form = None

        self._build_style()
        self._build_layout()
        self._render_exam()
        self._select_chapter(0)

    # ------------------------------------------------------------------ 样式
    def _build_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TButton", font=UI_FONT, padding=(10, 4))
        style.configure("TNotebook.Tab", font=UI_FONT, padding=(14, 6))

    # ------------------------------------------------------------------ 布局
    def _build_layout(self):
        top = tk.Frame(self, bg="#2f6fb5", height=40)
        top.pack(side="top", fill="x")
        tk.Label(top, text="Ophis", fg="white", bg="#2f6fb5",
                 font=("Georgia", 19, "bold"), padx=16, pady=5).pack(side="left")
        tk.Label(top, text="Python 复习", fg="white", bg="#2f6fb5",
                 font=UI_TITLE, padx=4, pady=5).pack(side="left")
        tk.Label(top, text="按老师 PPT 整理的 12 章 · 第 2 章 ~ 第 13 章",
                 fg="#dce9f7", bg="#2f6fb5", font=UI_FONT).pack(side="left", padx=10)

        body = tk.Frame(self)
        body.pack(side="top", fill="both", expand=True)

        # 左侧章节
        left = tk.Frame(body, width=252)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)
        tk.Label(left, text="章节目录", font=UI_FONT_BOLD, anchor="w", padx=8, pady=6).pack(fill="x")
        self.chapter_list = tk.Listbox(left, font=UI_FONT, activestyle="none",
                                       exportselection=False, borderwidth=0, highlightthickness=0)
        self.chapter_list.pack(fill="both", expand=True, padx=4, pady=(0, 6))
        for c in self.chapters:
            mark = "" if c.get("ready") else "（未写）"
            self.chapter_list.insert("end", "第%d章 %s%s" % (c["id"], c["title"], mark))
        self.chapter_list.bind("<<ListboxSelect>>", self._on_chapter_click)
        self.status_var = tk.StringVar(value="")
        tk.Label(left, textvariable=self.status_var, font=UI_FONT, fg="#666",
                 anchor="w", padx=8, justify="left", wraplength=230).pack(fill="x")

        # 右侧标签页
        right = tk.Frame(body)
        right.pack(side="left", fill="both", expand=True)
        self.notebook = ttk.Notebook(right)
        self.notebook.pack(fill="both", expand=True, padx=6, pady=6)

        self.tab_learn = tk.Frame(self.notebook)
        self.tab_quiz = tk.Frame(self.notebook)
        self.tab_exam = tk.Frame(self.notebook)
        self.tab_run = tk.Frame(self.notebook)
        self.tab_wrong = tk.Frame(self.notebook)
        self.notebook.add(self.tab_learn, text="学习")
        self.notebook.add(self.tab_quiz, text="刷题")
        self.notebook.add(self.tab_exam, text="模拟机考")
        self.notebook.add(self.tab_run, text="试跑")
        self.notebook.add(self.tab_wrong, text="错题本")

        self._build_learn()
        self._build_quiz()
        self._build_exam()
        self._build_run()
        self._build_wrong()
        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_changed)

    # ------------------------------------------------------------------ 学习
    def _build_learn(self):
        self.learn_text = tk.Text(self.tab_learn, wrap="word", font=UI_FONT,
                                  padx=14, pady=10, borderwidth=0, highlightthickness=0)
        scroll = ttk.Scrollbar(self.tab_learn, command=self.learn_text.yview)
        self.learn_text.configure(yscrollcommand=scroll.set)
        self.learn_text.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        t = self.learn_text
        t.tag_configure("title", font=UI_TITLE, foreground="#1c4f82", spacing1=4, spacing3=6)
        t.tag_configure("h", font=UI_FONT_BOLD, foreground="#1c4f82", spacing1=10, spacing3=2)
        t.tag_configure("p", lmargin1=6, lmargin2=6, spacing3=4)
        t.tag_configure("code", font=CODE_FONT, background="#f3f6f9",
                        lmargin1=18, lmargin2=18, spacing1=4)
        t.tag_configure("out", font=CODE_FONT, foreground="#0a6b3a",
                        lmargin1=18, lmargin2=18, spacing3=6)
        t.tag_configure("label", foreground="#8a5a00", font=UI_FONT)
        t.tag_configure("note", foreground="#666", font=UI_FONT)

    def _render_learn(self):
        t = self.learn_text
        t.configure(state="normal")
        t.delete("1.0", "end")
        c = self.chapters[self.chapter_index]
        t.insert("end", "第 %d 章 · %s\n" % (c["id"], c["title"]), "title")
        t.insert("end", "%s\n\n" % c.get("title_en", ""), "note")
        if not c.get("ready"):
            t.insert("end", "这一章的内容还没整理进复习程序（内容在陆续补）。\n")
            t.configure(state="disabled")
            return

        for s in c["sections"]:
            t.insert("end", s["h"] + "\n", "h")
            if s.get("p"):
                t.insert("end", s["p"] + "\n", "p")
            if s.get("code"):
                t.insert("end", s["code"] + "\n", "code")
                if s.get("out"):
                    t.insert("end", "输出：\n", "label")
                    t.insert("end", s["out"] + "\n", "out")
            t.insert("end", "\n")

        if c.get("examples"):
            t.insert("end", "—— 例题 ——\n", "h")
            for ex in c["examples"]:
                t.insert("end", "● " + ex["title"] + "\n", "h")
                t.insert("end", ex["code"] + "\n", "code")
                if ex.get("out"):
                    t.insert("end", "输出：\n", "label")
                    t.insert("end", ex["out"] + "\n", "out")
                if ex.get("note"):
                    t.insert("end", "说明：" + ex["note"] + "\n", "note")
                t.insert("end", "\n")
        t.configure(state="disabled")
        t.see("1.0")

    # ------------------------------------------------------------------ 题目表单
    def _mount_question(self, parent, q, prefill=None):
        """在 parent 里画一道题；返回读答案需要的控件。"""
        for w in parent.winfo_children():
            w.destroy()
        tk.Label(parent, text=q["q"], font=UI_FONT, anchor="w",
                 justify="left", wraplength=800).pack(fill="x", pady=(2, 4))
        if q.get("code"):
            box = tk.Text(parent, height=min(14, q["code"].count("\n") + 2),
                          font=CODE_FONT, bg="#f3f6f9", relief="flat", padx=8, pady=6,
                          borderwidth=0, highlightthickness=0)
            box.insert("1.0", q["code"])
            box.configure(state="disabled")
            box.pack(fill="x", pady=(0, 6))

        form = {"q": q, "type": q["type"]}
        if q["type"] == "choice":
            var = tk.IntVar(value=prefill if isinstance(prefill, int) and 0 <= prefill < 4 else -1)
            for i, opt in enumerate(q["options"]):
                tk.Radiobutton(parent, text="%s.  %s" % ("ABCD"[i], opt),
                               variable=var, value=i, font=UI_FONT,
                               anchor="w", justify="left", wraplength=780).pack(fill="x", anchor="w")
            form["var"] = var
        elif q["type"] == "output":
            tk.Label(parent, text="你写输出：", font=UI_FONT, anchor="w").pack(fill="x")
            box = tk.Text(parent, height=4, font=CODE_FONT, bg="#ffffff",
                          padx=8, pady=6, borderwidth=1, relief="solid")
            if prefill:
                box.insert("1.0", str(prefill))
            box.pack(fill="x", pady=(0, 6))
            form["box"] = box
        elif q["type"] == "fill":
            tk.Label(parent, text="把代码里的 ___ 换成：", font=UI_FONT, anchor="w").pack(fill="x")
            ent = tk.Entry(parent, font=CODE_FONT, bg="#ffffff")
            if prefill:
                ent.insert(0, str(prefill))
            ent.pack(fill="x", pady=(0, 6))
            form["entry"] = ent
        return form

    def _read_form(self, form):
        if form is None:
            return None
        if form["type"] == "choice":
            v = form["var"].get()
            return v if v >= 0 else None
        if form["type"] == "output":
            v = form["box"].get("1.0", "end-1c")
            return v if v.strip() != "" else None
        if form["type"] == "fill":
            v = form["entry"].get()
            return v if v.strip() != "" else None
        return None

    # ------------------------------------------------------------------ 刷题
    def _build_quiz(self):
        head = tk.Frame(self.tab_quiz)
        head.pack(fill="x")
        self.quiz_header = tk.Label(head, font=UI_FONT_BOLD, anchor="w",
                                    fg="#1c4f82", padx=6, pady=6)
        self.quiz_header.pack(side="left")
        self.btn_daily = ttk.Button(head, text="每日 5 题", command=self._start_daily)
        self.btn_daily.pack(side="right", padx=6)
        self.quiz_body = tk.Frame(self.tab_quiz)
        self.quiz_body.pack(fill="both", expand=True, padx=6)
        self.quiz_footer = tk.Frame(self.tab_quiz)
        self.quiz_footer.pack(fill="x", pady=6)
        self.feedback = tk.Label(self.quiz_footer, font=UI_FONT, anchor="w",
                                 justify="left", wraplength=720)
        self.feedback.pack(fill="x")
        btns = tk.Frame(self.quiz_footer)
        btns.pack(fill="x")
        self.btn_submit = ttk.Button(btns, text="提交", command=self._submit_answer)
        self.btn_submit.pack(side="left")
        self.btn_next = ttk.Button(btns, text="下一题 →", command=self._next_question)
        self.btn_next.pack(side="left", padx=8)
        self.quiz_stat = tk.Label(btns, font=UI_FONT, fg="#666")
        self.quiz_stat.pack(side="right")

    def _chapter_questions(self):
        cid = self.chapters[self.chapter_index]["id"]
        return [q for q in self.questions if q.get("ch") == cid]

    def _render_quiz(self):
        self.feedback.configure(text="")
        if self.daily is not None:
            self._render_daily()
            return
        for w in self.quiz_body.winfo_children():
            w.destroy()
        c = self.chapters[self.chapter_index]
        qs = self._chapter_questions()
        if not c.get("ready") or not qs:
            self.quiz_header.configure(text="第 %d 章 · 刷题" % c["id"])
            tk.Label(self.quiz_body, text="这一章还没有题。", font=UI_FONT).pack(anchor="w")
            self.quiz_stat.configure(text="")
            self.btn_submit.configure(state="disabled")
            self.btn_next.configure(state="disabled")
            return
        if not (0 <= self.q_index < len(qs)):
            self.q_index = 0
        q = qs[self.q_index]
        self.quiz_header.configure(
            text="第 %d 章 · 第 %d / %d 题 · %s" % (c["id"], self.q_index + 1, len(qs), TYPE_NAMES.get(q["type"], q["type"])))
        self._quiz_form = self._mount_question(self.quiz_body, q)
        self.btn_submit.configure(state="normal")
        self.btn_next.configure(state="normal", text="下一题 →")
        self._update_stat()

    def _render_daily(self):
        d = self.daily
        qs = d["list"]
        for w in self.quiz_body.winfo_children():
            w.destroy()
        if d["index"] >= len(qs):
            self.quiz_header.configure(text="每日 5 题 · 今日完成")
            tk.Label(self.quiz_body, text="今天的 5 题做完了。\n去错题本看看，或者继续刷章节题。",
                     font=UI_FONT, justify="left", anchor="w").pack(anchor="w", pady=20)
            self.feedback.configure(text="")
            self.btn_submit.configure(state="disabled")
            self.btn_next.configure(state="disabled")
            self.quiz_stat.configure(text="今日已完成 %d / 5" % len(self._daily_done()))
            return
        q = qs[d["index"]]
        self.quiz_header.configure(text="每日 5 题 · 第 %d / %d 题 · %s"
                                   % (d["index"] + 1, len(qs), TYPE_NAMES.get(q["type"], q["type"])))
        self._quiz_form = self._mount_question(self.quiz_body, q)
        self.btn_submit.configure(state="normal")
        self.btn_next.configure(state="normal", text="下一题 →" if d["index"] < len(qs) - 1 else "完成 →")
        self._update_stat()

    def _update_stat(self):
        if self.daily is not None:
            self.quiz_stat.configure(text="今日已完成 %d / 5" % len(self._daily_done()))
            return
        qs = self._chapter_questions()
        answers = self.progress.answers()
        done = [q for q in qs if q["id"] in answers]
        right = [q for q in done if answers[q["id"]].get("ok")]
        self.quiz_stat.configure(text="本章已做 %d / %d，对了 %d" % (len(done), len(qs), len(right)))

    def _submit_answer(self):
        if self.daily is not None:
            qs = self.daily["list"]
            if self.daily["index"] >= len(qs):
                return
            q = qs[self.daily["index"]]
        else:
            qs = self._chapter_questions()
            if not qs:
                return
            q = qs[self.q_index]
        val = self._read_form(self._quiz_form)
        if val is None:
            messagebox.showinfo("还没答", "先写完答案再提交。")
            return
        ok = check(q, val)
        self.progress.record(q["id"], ok, val)
        if self.daily is not None:
            self._mark_daily_done(q["id"])
        if ok:
            self.feedback.configure(text="✓ 对了。\n" + q.get("explain", ""), fg="#0a6b3a")
        else:
            if q["type"] == "choice":
                msg = "✗ 不对，正确答案是 %s。\n%s" % ("ABCD"[q["answer"]], q.get("explain", ""))
            elif q["type"] == "output":
                msg = "✗ 不对。\n正确输出：\n%s\n%s" % (q.get("answer", ""), q.get("explain", ""))
            else:
                ans = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
                msg = "✗ 不对。\n正确答案：%s\n%s" % (" 或 ".join(ans), q.get("explain", ""))
            self.feedback.configure(text=msg, fg="#b3261e")
        self.btn_submit.configure(state="disabled")
        self._update_stat()
        self._refresh_wrong_tab()

    def _next_question(self):
        if self.daily is not None:
            self.daily["index"] += 1
            self._render_quiz()
            return
        qs = self._chapter_questions()
        if not qs:
            return
        self.q_index = (self.q_index + 1) % len(qs)
        self._render_quiz()

    # ---- 每日 5 题 ----
    def _today(self):
        return datetime.date.today().isoformat()

    def _daily_done(self):
        d = self.progress.data.get("daily") or {}
        if d.get("date") != self._today():
            return []
        return list(d.get("done") or [])

    def _mark_daily_done(self, qid):
        d = self.progress.data.get("daily") or {}
        if d.get("date") != self._today():
            d = {"date": self._today(), "done": []}
        if qid not in d["done"]:
            d["done"].append(qid)
        self.progress.data["daily"] = d
        self.progress.save()

    def _start_daily(self):
        done = self._daily_done()
        if len(done) >= 5:
            messagebox.showinfo("每日 5 题", "今天的 5 题已经做完了。去错题本看看，或者继续刷章节题。")
            return
        answers = self.progress.answers()
        done_set = set(done)
        wrong = [q for q in self.questions
                 if q["id"] not in done_set and answers.get(q["id"], {}).get("ok") is False]
        unseen = [q for q in self.questions if q["id"] not in done_set and q["id"] not in answers]
        rest = [q for q in self.questions
                if q["id"] not in done_set and q["id"] in answers and answers[q["id"]].get("ok")]
        for pool in (wrong, unseen, rest):
            random.shuffle(pool)
        picked = (wrong + unseen + rest)[:5 - len(done)]
        if not picked:
            messagebox.showinfo("每日 5 题", "题库里没有题了。")
            return
        self.daily = {"list": picked, "index": 0}
        self.notebook.select(self.tab_quiz)
        self._render_quiz()

    # ------------------------------------------------------------------ 模拟机考
    def _build_exam(self):
        self.exam_frame = tk.Frame(self.tab_exam)
        self.exam_frame.pack(fill="both", expand=True)
        self._exam_mode_var = tk.StringVar(value="random")
        self._exam_mins_var = tk.IntVar(value=30)

    def _render_exam(self):
        for w in self.exam_frame.winfo_children():
            w.destroy()
        if self.exam is not None:
            self._render_exam_running()
        elif self.exam_result is not None:
            self._render_exam_result()
        else:
            self._render_exam_setup()

    def _render_exam_setup(self):
        f = self.exam_frame
        tk.Label(f, text="模拟机考", font=UI_TITLE, fg="#1c4f82",
                 anchor="w").pack(fill="x", padx=14, pady=(14, 2))
        tk.Label(f, text="从已写好的章节里抽题，计时；交卷后给分数、失分点，做错的进错题本。",
                 font=UI_FONT, anchor="w", justify="left", wraplength=720).pack(fill="x", padx=14)
        tk.Label(f, text="卷子：", font=UI_FONT_BOLD, anchor="w").pack(fill="x", padx=14, pady=(14, 2))
        wrong_n = len([q for q in self.questions
                       if self.progress.answers().get(q["id"], {}).get("ok") is False])
        for value, text in [
            ("random", "随机卷 —— 30 题，从各章抽"),
            ("fixed", "固定期末卷 —— 每章 1 选择 + 1 读代码 + 1 填空"),
            ("wrong", "错题卷 —— 从错过的题里抽（现在 %d 道）" % wrong_n),
        ]:
            rb = tk.Radiobutton(f, text=text, variable=self._exam_mode_var, value=value,
                                font=UI_FONT, anchor="w", justify="left")
            rb.pack(fill="x", padx=28)
            if value == "wrong" and wrong_n < 5:
                rb.configure(state="disabled")
        tk.Label(f, text="时间：", font=UI_FONT_BOLD, anchor="w").pack(fill="x", padx=14, pady=(14, 2))
        row = tk.Frame(f)
        row.pack(fill="x", padx=28)
        for mins in (30, 60, 90):
            tk.Radiobutton(row, text="%d 分钟" % mins, variable=self._exam_mins_var, value=mins,
                           font=UI_FONT).pack(side="left", padx=(0, 18))
        hist = self.progress.data.get("exams") or []
        if hist:
            last = hist[-1]
            tk.Label(f, text="上次成绩：%s %d / %d（%s）" % (
                MODE_NAMES.get(last.get("mode"), last.get("mode")), last.get("score", 0),
                last.get("total", 0), last.get("date", "")),
                font=UI_FONT, fg="#666", anchor="w").pack(fill="x", padx=14, pady=(14, 0))
        ttk.Button(f, text="开始考试", command=self._start_exam).pack(anchor="w", padx=14, pady=16)

    def _start_exam(self):
        mode = self._exam_mode_var.get()
        if mode == "wrong":
            qs = self._make_wrong()
            if len(qs) < 5:
                messagebox.showinfo("错题卷", "错题还不够 5 道，先去刷题或考一次吧。")
                return
        elif mode == "fixed":
            qs = self._make_fixed()
        else:
            qs = self._make_random()
        if not qs:
            messagebox.showinfo("模拟机考", "还没有可以出题的内容。")
            return
        mins = int(self._exam_mins_var.get())
        now = time.time()
        self.exam = {"questions": qs, "index": 0, "answers": {}, "started": now,
                     "deadline": now + mins * 60, "mode": mode, "mins": mins}
        self._render_exam()
        self._schedule_exam_tick()

    def _make_random(self, n=30):
        per = {}
        for q in self.questions:
            per.setdefault(q["ch"], []).append(q)
        keys = [c["id"] for c in self.chapters if c.get("ready")]
        random.shuffle(keys)
        for k in keys:
            random.shuffle(per.get(k, []))
        out = []
        while len(out) < n:
            added = False
            for k in keys:
                if per.get(k) and len(out) < n:
                    out.append(per[k].pop())
                    added = True
            if not added:
                break
        return out

    def _make_fixed(self):
        out = []
        for c in self.chapters:
            if not c.get("ready"):
                continue
            qs = [q for q in self.questions if q["ch"] == c["id"]]
            for t in ("choice", "output", "fill"):
                q = next((x for x in qs if x["type"] == t), None)
                if q:
                    out.append(q)
        return out

    def _make_wrong(self):
        ids = [qid for qid, rec in self.progress.answers().items() if not rec.get("ok")]
        qs = [self.by_id[qid] for qid in ids if qid in self.by_id]
        random.shuffle(qs)
        return qs[:30]

    def _render_exam_running(self):
        ex = self.exam
        f = self.exam_frame
        self.exam_head = tk.Label(f, font=UI_FONT_BOLD, fg="#1c4f82", anchor="w", padx=6, pady=6)
        self.exam_head.pack(fill="x")
        self.exam_body = tk.Frame(f)
        self.exam_body.pack(fill="both", expand=True, padx=6)
        q = ex["questions"][ex["index"]]
        self._exam_form = self._mount_question(self.exam_body, q, prefill=ex["answers"].get(q["id"]))
        btns = tk.Frame(f)
        btns.pack(fill="x", pady=6, padx=6)
        ttk.Button(btns, text="← 上一题", command=self._exam_prev).pack(side="left")
        ttk.Button(btns, text="下一题 →", command=self._exam_next).pack(side="left", padx=6)
        ttk.Button(btns, text="交卷", command=self._exam_confirm_submit).pack(side="right")
        ttk.Button(btns, text="放弃", command=self._exam_abort).pack(side="right", padx=6)
        self._update_exam_head()

    def _update_exam_head(self):
        ex = self.exam
        if ex is None:
            return
        left = max(0, ex["deadline"] - time.time())
        self.exam_head.configure(
            text="第 %d / %d 题 · 已答 %d · 剩余 %s · %s"
                 % (ex["index"] + 1, len(ex["questions"]), len(ex["answers"]),
                    fmt_secs(left), MODE_NAMES.get(ex["mode"], ex["mode"])))

    def _schedule_exam_tick(self):
        if self.exam is None:
            return
        if time.time() >= self.exam["deadline"]:
            self._finish_exam()
            return
        self._update_exam_head()
        self.after(500, self._schedule_exam_tick)

    def _save_exam_current(self):
        ex = self.exam
        if ex is None:
            return
        q = ex["questions"][ex["index"]]
        val = self._read_form(self._exam_form)
        if val is None:
            ex["answers"].pop(q["id"], None)
        else:
            ex["answers"][q["id"]] = val

    def _exam_prev(self):
        self._save_exam_current()
        ex = self.exam
        if ex["index"] > 0:
            ex["index"] -= 1
        self._render_exam_running()

    def _exam_next(self):
        self._save_exam_current()
        ex = self.exam
        if ex["index"] < len(ex["questions"]) - 1:
            ex["index"] += 1
        self._render_exam_running()

    def _exam_confirm_submit(self):
        self._save_exam_current()
        ex = self.exam
        unanswered = len(ex["questions"]) - len(ex["answers"])
        msg = "还有 %d 题没答，确定交卷？" % unanswered if unanswered else "确定交卷？"
        if messagebox.askyesno("交卷", msg):
            self._finish_exam()

    def _exam_abort(self):
        if messagebox.askyesno("放弃考试", "放弃这场模拟考？这一场不会记成绩。"):
            self.exam = None
            self.exam_result = None
            self._render_exam()

    def _finish_exam(self):
        ex = self.exam
        if ex is None:
            return
        self._save_exam_current()
        qs = ex["questions"]
        details = []
        score = 0
        for q in qs:
            given = ex["answers"].get(q["id"])
            ok = given is not None and check(q, given)
            if ok:
                score += 1
            self.progress.record(q["id"], ok, given)
            details.append({"q": q, "given": given, "ok": ok})
        secs = int(time.time() - ex["started"])
        self.progress.data.setdefault("exams", []).append({
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "mode": ex["mode"], "score": score, "total": len(qs), "seconds": secs,
        })
        self.progress.save()
        self.exam = None
        self.exam_result = {"score": score, "total": len(qs), "mode": ex["mode"],
                            "seconds": secs, "details": details}
        self._render_exam()
        self._refresh_wrong_tab()

    def _render_exam_result(self):
        res = self.exam_result
        f = self.exam_frame
        tk.Label(f, text="%s 成绩：%d / %d" % (MODE_NAMES.get(res["mode"], res["mode"]),
                                             res["score"], res["total"]),
                 font=UI_TITLE, fg="#1c4f82", anchor="w").pack(fill="x", padx=14, pady=(14, 2))
        tk.Label(f, text="用时 %s　做错的题已经进了错题本。" % fmt_secs(res["seconds"]),
                 font=UI_FONT, fg="#666", anchor="w").pack(fill="x", padx=14)
        fail = [d for d in res["details"] if not d["ok"]]
        stats = tag_stats([d["q"] for d in fail], {d["q"]["id"]: {"ok": False} for d in fail})
        if stats:
            tk.Label(f, text="本次失分点：" + "  ".join("%s×%d" % (k, v) for k, v in stats[:12]),
                     font=UI_FONT, fg="#8a5a00", anchor="w", justify="left",
                     wraplength=760).pack(fill="x", padx=14, pady=(8, 2))
        txt = tk.Text(f, wrap="word", font=UI_FONT, height=10,
                      padx=10, pady=8, borderwidth=0, highlightthickness=0)
        scroll = ttk.Scrollbar(f, command=txt.yview)
        txt.configure(yscrollcommand=scroll.set)
        txt.pack(side="left", fill="both", expand=True, padx=(14, 0), pady=8)
        scroll.pack(side="right", fill="y", pady=8)
        txt.tag_configure("h", font=UI_FONT_BOLD, foreground="#1c4f82", spacing1=8)
        txt.tag_configure("code", font=CODE_FONT, background="#f3f6f9", lmargin1=16)
        txt.tag_configure("note", foreground="#666", font=UI_FONT)
        txt.tag_configure("bad", foreground="#b3261e", font=UI_FONT)
        for i, d in enumerate(res["details"], 1):
            q = d["q"]
            txt.insert("end", "%s  %d. %s\n" % ("✓" if d["ok"] else "✗", i, q["q"].split("\n")[0]), "h")
            if q.get("code"):
                txt.insert("end", q["code"] + "\n", "code")
            if not d["ok"]:
                if d["given"] is None:
                    txt.insert("end", "你：未作答\n", "bad")
                else:
                    txt.insert("end", "你：%s\n" % str(d["given"]).replace("\n", " ⏎ "), "bad")
                ans = q.get("answer")
                if q["type"] == "choice":
                    ans = "ABCD"[ans]
                elif isinstance(ans, list):
                    ans = " 或 ".join(ans)
                txt.insert("end", "正确答案：%s\n" % ans)
                txt.insert("end", "解析：%s\n" % q.get("explain", ""), "note")
            txt.insert("end", "\n", "note")
        txt.configure(state="disabled")
        btns = tk.Frame(f)
        btns.pack(fill="x", padx=14, pady=6)
        ttk.Button(btns, text="再考一次", command=self._exam_again).pack(side="left")
        ttk.Button(btns, text="去错题本", command=self._goto_wrong_tab).pack(side="left", padx=8)

    def _exam_again(self):
        self.exam_result = None
        self._render_exam()

    def _goto_wrong_tab(self):
        self._refresh_wrong_tab()
        self.notebook.select(self.tab_wrong)

    # ------------------------------------------------------------------ 试跑
    def _build_run(self):
        tk.Label(self.tab_run, text="随手写点 Python，用本机 Python 跑一下（不会保存到进度里）：",
                 font=UI_FONT, anchor="w", padx=8, pady=6).pack(fill="x")
        self.run_input = tk.Text(self.tab_run, height=14, font=CODE_FONT,
                                 bg="#fbfdff", padx=8, pady=6)
        self.run_input.pack(fill="x", padx=8)
        self.run_input.insert("1.0", "print(\"Hello, Python!\")\nfor i in range(3):\n    print(i)\n")
        ttk.Button(self.tab_run, text="运行", command=self._run_code).pack(anchor="w", padx=8, pady=6)
        tk.Label(self.tab_run, text="输出：", font=UI_FONT, anchor="w", padx=8).pack(fill="x")
        self.run_output = tk.Text(self.tab_run, height=12, font=CODE_FONT,
                                  bg="#0d1b2a", fg="#dfe9f3", padx=8, pady=6)
        self.run_output.pack(fill="both", expand=True, padx=8, pady=(0, 8))

    def _run_code(self):
        code = self.run_input.get("1.0", "end-1c")
        res = run_python(code)
        self.run_output.configure(state="normal", fg="#dfe9f3", bg="#0d1b2a")
        self.run_output.delete("1.0", "end")
        text = res["out"]
        if res["err"]:
            text += ("\n" if text else "") + res["err"]
        if not text:
            text = "（没有输出）"
        self.run_output.insert("1.0", text.rstrip("\n"))
        self.run_output.configure(state="disabled")

    # ------------------------------------------------------------------ 错题本
    def _build_wrong(self):
        self.wrong_text = tk.Text(self.tab_wrong, wrap="word", font=UI_FONT,
                                  padx=12, pady=10, borderwidth=0, highlightthickness=0)
        scroll = ttk.Scrollbar(self.tab_wrong, command=self.wrong_text.yview)
        self.wrong_text.configure(yscrollcommand=scroll.set)
        self.wrong_text.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.wrong_text.tag_configure("title", font=UI_TITLE, foreground="#1c4f82", spacing3=6)
        self.wrong_text.tag_configure("h", font=UI_FONT_BOLD, foreground="#1c4f82", spacing1=10)
        self.wrong_text.tag_configure("code", font=CODE_FONT, background="#f3f6f9", lmargin1=16)
        self.wrong_text.tag_configure("note", font=UI_FONT, foreground="#666")

    def _refresh_wrong_tab(self):
        t = self.wrong_text
        t.configure(state="normal")
        t.delete("1.0", "end")
        answers = self.progress.answers()
        wrong = [q for q in self.questions if answers.get(q["id"], {}).get("ok") is False]
        t.insert("end", "错题本\n", "title")
        if not wrong:
            t.insert("end", "还没有错题。去刷题里做几道吧。\n", "note")
        else:
            t.insert("end", "一共 %d 道做错过的题，按章节列在下面。\n\n" % len(wrong), "note")
            for c in self.chapters:
                qs = [q for q in wrong if q.get("ch") == c["id"]]
                if not qs:
                    continue
                t.insert("end", "第 %d 章 · %s\n" % (c["id"], c["title"]), "h")
                for q in qs:
                    t.insert("end", "  · " + q["q"].split("\n")[0] + "\n")
                    if q.get("code"):
                        t.insert("end", q["code"] + "\n", "code")
                    ans = q.get("answer")
                    if q["type"] == "choice":
                        ans = "ABCD"[ans]
                    elif isinstance(ans, list):
                        ans = " 或 ".join(ans)
                    t.insert("end", "    答案：%s　%s\n" % (ans, q.get("explain", "")), "note")
                t.insert("end", "\n")
            stats = tag_stats(self.questions, answers)
            if stats:
                t.insert("end", "失分最多的知识点：\n", "h")
                t.insert("end", "  " + "  ".join("%s×%d" % (k, v) for k, v in stats[:10]) + "\n", "note")
        t.configure(state="disabled")

    def _on_tab_changed(self, event=None):
        try:
            idx = self.notebook.index(self.notebook.select())
        except tk.TclError:
            return
        if idx == 3:
            self.run_input.focus_set()
        elif idx == 4:
            self._refresh_wrong_tab()

    # ------------------------------------------------------------------ 章节切换
    def _on_chapter_click(self, event=None):
        sel = self.chapter_list.curselection()
        if sel:
            self._select_chapter(sel[0])

    def _select_chapter(self, index):
        self.chapter_index = index
        self.q_index = 0
        self.daily = None
        self.chapter_list.selection_clear(0, "end")
        self.chapter_list.selection_set(index)
        self.chapter_list.see(index)
        self._render_learn()
        self._render_quiz()
        c = self.chapters[index]
        nq = len(self._chapter_questions())
        self.status_var.set("第 %d 章\n%s\n本章 %d 题" % (c["id"], c["title"], nq))


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
