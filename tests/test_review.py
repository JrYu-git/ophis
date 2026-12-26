# -*- coding: utf-8 -*-
"""纯逻辑测试：数据完整性、判题、输出题与真实运行一致、进度存档。不用起窗口。"""
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from pyreview.data import load_chapters, load_questions
from pyreview.progress import Progress
from pyreview.quiz import check, normalize_output, tag_stats
from pyreview.runner import run_python


class DataTests(unittest.TestCase):
    def test_chapters(self):
        chapters = load_chapters()
        self.assertEqual(len(chapters), 12)
        self.assertEqual([c["id"] for c in chapters], list(range(2, 14)))
        for c in chapters:
            self.assertTrue(c["ready"], "第 %s 章还没有内容" % c["id"])
            self.assertTrue(c["sections"], "第 %s 章没有要点" % c["id"])
            self.assertTrue(c["examples"], "第 %s 章没有例题" % c["id"])

    def test_questions_shape(self):
        questions = load_questions()
        self.assertGreaterEqual(len(questions), 200)
        ids = set()
        chs = set()
        kinds = {}
        for q in questions:
            self.assertNotIn(q["id"], ids)
            ids.add(q["id"])
            chs.add(q.get("ch"))
            kinds[q["type"]] = kinds.get(q["type"], 0) + 1
            self.assertIn(q["type"], ("choice", "output", "fill"))
            self.assertTrue(q.get("tags"), "%s 没有 tag" % q["id"])
            self.assertTrue(q.get("explain"), "%s 没有解析" % q["id"])
            if q["type"] == "choice":
                self.assertEqual(len(q["options"]), 4)
                self.assertTrue(0 <= q["answer"] < 4)
            else:
                self.assertTrue(q.get("code"))
                self.assertTrue(q.get("answer"))
            if q["type"] == "fill":
                self.assertEqual(str(q["code"]).count("___"), 1, "%s 的 ___ 不是恰好一个" % q["id"])
                self.assertTrue(q.get("out"), "%s 没有 out" % q["id"])
        self.assertEqual(chs, set(range(2, 14)))
        self.assertTrue(kinds.get("output", 0) > 0)
        self.assertTrue(kinds.get("fill", 0) > 0)


class QuizTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize_output("a \n b\n\n"), "a\n b")
        self.assertEqual(normalize_output("1 2 3 "), "1 2 3")

    def test_check_choice_and_output(self):
        q = {"type": "choice", "answer": 2, "options": ["a", "b", "c", "d"]}
        self.assertTrue(check(q, 2))
        self.assertFalse(check(q, 1))
        q2 = {"type": "output", "answer": "1 2 3"}
        self.assertTrue(check(q2, "1 2 3 "))
        self.assertFalse(check(q2, "1 2 4"))
        q3 = {"type": "fill", "answer": ["range(5)", " range( 5 ) "]}
        self.assertTrue(check(q3, "range(5)"))
        self.assertTrue(check(q3, " range( 5 ) "))
        self.assertFalse(check(q3, "range(6)"))
        self.assertFalse(check(q3, None))

    def test_tag_stats(self):
        qs = [{"id": "a", "tags": ["循环", "range"]}, {"id": "b", "tags": ["循环"]}]
        stats = tag_stats(qs, {"a": {"ok": False}, "b": {"ok": True}})
        self.assertEqual(stats, [("range", 1), ("循环", 1)])

    def test_output_questions_match_real_python(self):
        for q in load_questions():
            if q["type"] != "output":
                continue
            res = run_python(q["code"], timeout=10)
            self.assertTrue(res["ok"], "%s 运行失败: %s" % (q["id"], res["err"]))
            self.assertEqual(normalize_output(res["out"]), normalize_output(q["answer"]),
                             "%s 的答案和实际输出不一致" % q["id"])


class ProgressTests(unittest.TestCase):
    def test_save_and_reload(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "progress.json")
            pr = Progress(p)
            pr.record("ch2-q01", True, 1)
            pr.record("ch2-q02", False, 3)
            pr2 = Progress(p)
            self.assertEqual(pr2.answers()["ch2-q01"]["ok"], True)
            self.assertEqual(pr2.wrong_ids(), ["ch2-q02"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
