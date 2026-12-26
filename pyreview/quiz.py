"""判题和统计。纯函数，方便测试。"""


def normalize_output(text):
    """把一段输出规范化再比较：去行尾空白、去末尾空行、统一换行。"""
    lines = str(text).replace("\r\n", "\n").replace("\r", "\n").split("\n")
    lines = [line.rstrip() for line in lines]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def normalize_blank(text):
    """填空题：去首尾空白，把连续空白压成一个空格。"""
    return " ".join(str(text).split())


def check(question, given):
    """given：choice 题是选项下标（int），output / fill 题是用户写的字符串。"""
    if given is None:
        return False
    if question["type"] == "choice":
        return given == question["answer"]
    if question["type"] == "output":
        return normalize_output(given) == normalize_output(question["answer"])
    if question["type"] == "fill":
        answers = question["answer"] if isinstance(question["answer"], list) else [question["answer"]]
        return normalize_blank(given) in [normalize_blank(a) for a in answers]
    return False


def tag_stats(questions, answers):
    """answers: {qid: {'ok': bool}}；返回做错/没做的题按 tag 的计数，从多到少。"""
    by_id = {q["id"]: q for q in questions}
    counts = {}
    for qid, rec in answers.items():
        q = by_id.get(qid)
        if not q or rec.get("ok"):
            continue
        for tag in q.get("tags", []):
            counts[tag] = counts.get(tag, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
