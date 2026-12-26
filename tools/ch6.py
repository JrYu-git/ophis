# -*- coding: utf-8 -*-
"""第 6 章：元组（内容来自老师 PPT Chapter 6 Tuples）。"""

CHAPTER = {
    "id": 6,
    "title": "元组",
    "title_en": "Tuples",
    "ready": True,
    "sections": [
        {
            "h": "认识元组",
            "p": "元组和列表很像，都是用来存放一组相关数据的序列。区别有两点："
                 "元组用圆括号 () 定义，列表用方括号 []；元组的元素不能修改。"
                 "可以把元组理解成“不能修改的列表”。",
            "code": "t = (\"red\", \"green\", \"blue\", 5)\nprint(t)\nprint(type(t).__name__)",
        },
        {
            "h": "单元素元组别忘了逗号",
            "p": "元组只有 1 个元素时，后面的逗号不能省：(\"red\",) 才是单元素元组，"
                 "而 (\"red\") 只是加了括号的字符串。定义多个元素时也可以不写圆括号，"
                 "直接用逗号隔开（如 a = 1, 2, 3）。",
            "code": "a = (\"red\")\nb = (\"red\",)\nprint(type(a).__name__, type(b).__name__)\nprint(b)",
        },
        {
            "h": "元组不可变",
            "p": "元组一旦定义好，既不能增加元素，也不能修改或删除元素。"
                 "尝试给元组某个下标赋值会抛出 TypeError。",
            "code": "t = (1, 2, 3)\ntry:\n    t[0] = 10\nexcept TypeError:\n    print(\"元组的元素不能修改\")\nprint(t)",
        },
        {
            "h": "下标与切片",
            "p": "元组和列表一样从下标 0 开始取元素，负下标从末尾数（-1 是最后一个）。"
                 "切片 t[起始:结束] 不包含结束下标，取出来的仍然是元组；"
                 "t[::-1] 可以把元组倒过来。",
            "code": "t = (\"January\", \"February\", \"March\", \"April\")\nprint(t[0], t[-1])\nprint(t[1:3])\nprint(t[::-1])",
        },
        {
            "h": "遍历元组与常用操作",
            "p": "for 变量 in 元组: 依次取出每个元素；len() 求元素个数；"
                 "in / not in 判断元素在不在元组里；count() 数某个元素出现几次；"
                 "index() 找某个元素第一次出现的下标。",
            "code": "t = (1, 2, 2, 3)\nprint(len(t), t.count(2), t.index(3))\nfor x in t:\n    print(x, end=\" \")\nprint()\nprint(2 in t, 5 in t)",
        },
        {
            "h": "连接与重复",
            "p": "元组之间可以用 + 拼接、用 * 重复，结果仍然是元组。"
                 "注意 (5,) 才是只含一个元素的元组，少了逗号的 (5) 只是数字 5。",
            "code": "a = (1, 2)\nprint(a + (3, 4))\nprint(a * 3)\nprint((5,))",
        },
        {
            "h": "序列与类型转换",
            "p": "列表、元组、字符串都属于序列：元素有序，可以通过下标访问，"
                 "也可以用 list()、tuple() 在它们之间转换。list(字符串) 会把每个字符拆成列表元素；"
                 "字符串的 split() 按分隔符拆成列表，分隔符省略时默认按空白拆分。",
            "code": "s = \"red green blue\"\nprint(s.split())\nprint(tuple(s.split()))\nprint(list((1, 2, 3)))\nprint(tuple([4, 5]))\nprint(tuple(\"abc\"))",
        },
        {
            "h": "元组解包",
            "p": "把元组里的元素依次赋给多个变量，叫解包。遍历“由元组组成的列表”时，"
                 "也可以直接在 for 里解包，写起来更清楚。",
            "code": "point = (3, 4)\nx, y = point\nprint(x, y)\npairs = [(\"松饼\", \"红茶\"), (\"三明治\", \"咖啡\")]\nfor snack, drink in pairs:\n    print(snack, \"+\", drink)",
        },
    ],
    "examples": [
        {
            "title": "筛选法求 300 以内素数",
            "code": "limit = 300\nis_prime = [1] * (limit + 1)\nis_prime[0] = is_prime[1] = 0\n"
                    "for i in range(2, limit + 1):\n"
                    "    if is_prime[i]:\n"
                    "        for j in range(i * i, limit + 1, i):\n"
                    "            is_prime[j] = 0\n"
                    "primes = tuple(i for i in range(2, limit + 1) if is_prime[i])\n"
                    "print(\"300 以内素数个数:\", len(primes))\n"
                    "print(\"前 10 个:\", primes[:10])\n"
                    "print(\"最大的一个:\", primes[-1])",
            "note": "先把所有数标记为 1，把 0、1 标记为 0，然后把每个素数 i 的倍数（从 i*i 起）标记为 0；"
                    "最后保留下来的下标就是素数。结果放进元组里，正好演示元组也能切片。",
        },
        {
            "title": "二分查找：找 x=4",
            "code": "ls = [1, 3, 4, 6, 8, 10, 12]\nx = 4\nlow, high = 0, len(ls) - 1\n"
                    "while low <= high:\n"
                    "    mid = (low + high) // 2\n"
                    "    if ls[mid] == x:\n"
                    "        print(\"找到\", x, \"下标是\", mid)\n"
                    "        break\n"
                    "    elif ls[mid] < x:\n"
                    "        low = mid + 1\n"
                    "    else:\n"
                    "        high = mid - 1\n"
                    "else:\n"
                    "    print(\"没找到\", x)",
            "note": "每一轮比较中间元素 ls[mid]：相等就找到；x 更大就去右半边 (mid, high]；"
                    "更小就去左半边 [low, mid)，直到 low > high 为止。",
        },
        {
            "title": "下午茶套餐搭配",
            "code": "snacks = [\"松饼\", \"提拉米苏\", \"芝士蛋糕\", \"三明治\"]\n"
                    "drinks = [\"红茶\", \"咖啡\", \"橙汁\"]\n"
                    "menus = []\n"
                    "for snack in snacks:\n"
                    "    for drink in drinks:\n"
                    "        menus.append((snack, drink))\n"
                    "print(\"一共\", len(menus), \"种套餐\")\n"
                    "for menu in menus:\n"
                    "    print(menu)",
            "note": "糕点和饮料各取一款，用嵌套 for 循环两两配对；每一份套餐 (snack, drink) "
                    "是一个元组，放进列表 menus 里。",
        },
        {
            "title": "食堂问卷评语统计",
            "code": "comments = ['不满意', '一般', '满意', '很满意']\n"
                    "result = \"不满意,一般,很满意,一般,不满意,很满意,满意,一般,一般,\" \\\n"
                    "         \"不满意,满意,满意,满意,满意,满意,一般,很满意,一般,满意,\" \\\n"
                    "         \"不满意,满意,一般,不满意,满意,不满意,满意,很满意,很满意,\" \\\n"
                    "         \"满意,满意,不满意,满意,不满意,满意,一般,很满意,不满意,\" \\\n"
                    "         \"一般,很满意,满意,很满意,不满意,很满意,不满意,很满意,\" \\\n"
                    "         \"满意,满意,很满意,一般,很满意,满意,满意,很满意,不满意,\" \\\n"
                    "         \"很满意,满意,不满意,满意,不满意,满意,很满意,满意,很满意,\" \\\n"
                    "         \"一般,很满意,很满意,很满意,不满意,满意,一般,一般,一般,\" \\\n"
                    "         \"一般,不满意,不满意,满意,很满意,很满意,满意,满意,很满意,\" \\\n"
                    "         \"很满意,一般,一般,很满意,一般,一般,满意,很满意,一般\"\n"
                    "result_list = result.split(',')\n"
                    "counts = [result_list.count(c) for c in comments]\n"
                    "most = max(counts)\n"
                    "most_comment = comments[counts.index(most)]\n"
                    "print(\"共收到问卷:\", len(result_list))\n"
                    "for c, n in zip(comments, counts):\n"
                    "    print(c, n)\n"
                    "print(\"出现最多的评语:\", most_comment)",
            "note": "字符串先用 split(',') 拆成列表，再用 count() 分别统计四种评语；"
                    "max() 找到最大次数，index() 找到它对应的评语。"
                    "comments 与 counts 用下标一一对应。",
        },
        {
            "title": "模拟掷两个骰子 100000 次",
            "code": "from random import random\nfaces = [0] * 13\nfor _ in range(100000):\n"
                    "    face1 = int(random() * 100) % 6 + 1\n"
                    "    face2 = int(random() * 100) % 6 + 1\n"
                    "    faces[face1 + face2] += 1\n"
                    "for i in range(2, 13):\n"
                    "    print(\"点数 {} 出现 {} 次, 概率 {:.2%}\".format(i, faces[i], faces[i] / 100000))",
            "note": "两个骰子要分别生成 1~6 的随机数再求和，这样 2 和 12 出现的概率才比 7 小；"
                    "这里每次都重新随机，输出不固定，所以标了 no_run。",
            "no_run": True,
        },
        {
            "title": "最长单词的长度",
            "code": "sentence = \"Python is easy to learn\"\n"
                    "words = sentence.split()\n"
                    "longest = max(words, key=len)\n"
                    "print(\"最长单词:\", longest)\n"
                    "print(\"长度:\", len(longest))",
            "note": "用 split() 把英文句子按空格拆成单词列表，再用 max(words, key=len) "
                    "找出最长的单词。",
        },
        {
            "title": "武侠属性评分统计",
            "code": "attrs = [\"筋骨\", \"敏捷\", \"气势\", \"反应\", \"技巧\", \"内力\"]\n"
                    "tables = [['萧峰', 20, 17, 20, 20, 18, 19],\n"
                    "          ['杨过', 18, 19, 17, 20, 18, 18],\n"
                    "          ['令狐冲', 12, 17, 14, 20, 19, 13],\n"
                    "          ['张无忌', 20, 17, 15, 14, 20, 20],\n"
                    "          ['郭靖', 19, 18, 19, 18, 19, 20]]\n"
                    "names = [item[0] for item in tables]\n"
                    "scores = [item[1:] for item in tables]\n"
                    "totals = [sum(item) for item in scores]\n"
                    "avgs = []\n"
                    "for j in range(6):\n"
                    "    avgs.append(sum([scores[i][j] for i in range(5)]) / 5)\n"
                    "print(\"五位大侠的总分是:\")\n"
                    "for i in range(5):\n"
                    "    print(\"{:<6}:{:>4}\".format(names[i], totals[i]))\n"
                    "print(\"不同属性的平均分是:\")\n"
                    "for i in range(6):\n"
                    "    print(\"{:<8}:{:>4}\".format(attrs[i], avgs[i]))\n"
                    "print(\"总分最高的大侠是:\", names[totals.index(max(totals))])",
            "note": "用列表推导取出名字列和评分列，再按行求和、按列求平均。"
                    "列表和元组都支持下标，这类统计写法是后面常用的套路。",
        },
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch6-q01", "type": "choice", "tags": ["元组", "语法"],
     "q": "Python 里定义元组用哪对符号？",
     "options": ["( )", "[ ]", "{ }", "< >"], "answer": 0,
     "explain": "元组用圆括号 ( )；列表用方括号 [ ]；字典和集合用花括号 { }。"},
    {"id": "ch6-q02", "type": "choice", "tags": ["元组", "单元素"],
     "q": "下面哪一句定义的是单元素元组？",
     "options": ["(\"a\")", "(\"a\",)", "[\"a\"]", "{\"a\"}"], "answer": 1,
     "explain": "只有 1 个元素时，后面的逗号不能省：(\"a\",) 才是元组；(\"a\") 只是字符串。"},
    {"id": "ch6-q03", "type": "choice", "tags": ["元组", "不可变"],
     "q": "关于元组，下面说法正确的是？",
     "options": ["元组里的元素可以随意修改", "元组定义后不能增加、修改或删除元素",
                 "元组用方括号定义", "元组里不能存放数字"], "answer": 1,
     "explain": "元组是不可变的：定义好之后既不能增加元素，也不能修改元素。"},
    {"id": "ch6-q04", "type": "choice", "tags": ["元组", "下标"],
     "q": "t = (10, 20, 30)，t[-1] 的值是？",
     "options": ["10", "20", "30", "报错"], "answer": 2,
     "explain": "负下标从末尾数，-1 是最后一个元素 30。"},
    {"id": "ch6-q05", "type": "choice", "tags": ["元组", "len"],
     "q": "len((1, 2, 3)) 的值是？",
     "options": ["2", "3", "4", "1"], "answer": 1,
     "explain": "len() 返回元组里元素的个数，这里是 3。"},
    {"id": "ch6-q06", "type": "choice", "tags": ["元组", "转换"],
     "q": "tuple([1, 2, 3]) 的结果是？",
     "options": ["[1, 2, 3]", "(1, 2, 3)", "{1, 2, 3}", "1, 2, 3"], "answer": 1,
     "explain": "tuple() 把列表转换成元组，结果用圆括号表示。"},
    {"id": "ch6-q07", "type": "choice", "tags": ["元组", "转换"],
     "q": "list((1, 2)) 的结果是？",
     "options": ["(1, 2)", "[1, 2]", "{1, 2}", "报错"], "answer": 1,
     "explain": "list() 把元组转换成列表，结果用方括号表示。"},
    {"id": "ch6-q08", "type": "choice", "tags": ["元组", "不可变"],
     "q": "t = (1, 2, 3) 之后，下面哪一句会报错？",
     "options": ["print(t[0])", "print(len(t))", "t[0] = 5", "t[1:]"],
     "answer": 2,
     "explain": "元组的元素不能被修改，所以对 t[0] 赋值会抛出 TypeError。"},
    {"id": "ch6-q09", "type": "choice", "tags": ["元组", "切片"],
     "q": "t = (1, 2, 3, 4)，t[1:3] 的结果是？",
     "options": ["(1, 2)", "(2, 3)", "(2, 3, 4)", "[2, 3]"], "answer": 1,
     "explain": "切片左闭右开，[1:3) 取下标 1、2，结果是元组 (2, 3)。"},
    {"id": "ch6-q10", "type": "choice", "tags": ["元组", "方法"],
     "q": "t = (1, 2, 2, 3)，t.count(2) 的值是？",
     "options": ["1", "2", "3", "4"], "answer": 1,
     "explain": "count(值) 数这个值在元组里出现了几次，2 出现了两次。"},
    # ---------------- 读代码写输出 ----------------
    {"id": "ch6-o01", "type": "output", "tags": ["元组", "下标"],
     "q": "下面这段代码输出什么？",
     "code": "t = (1, 2, 3)\nprint(t[0], t[-1])", "answer": "1 3",
     "explain": "t[0] 是第一个元素 1，t[-1] 是最后一个元素 3。"},
    {"id": "ch6-o02", "type": "output", "tags": ["元组", "连接"],
     "q": "下面这段代码输出什么？",
     "code": "t = (\"a\", \"b\")\nprint(t + (\"c\",))", "answer": "('a', 'b', 'c')",
     "explain": "元组用 + 拼接；(\"c\",) 是只含一个元素的元组，逗号不能少。"},
    {"id": "ch6-o03", "type": "output", "tags": ["元组", "转换"],
     "q": "下面这段代码输出什么？",
     "code": "print(tuple(\"abc\"))", "answer": "('a', 'b', 'c')",
     "explain": "tuple(字符串) 会把每个字符依次变成元组的元素。"},
    {"id": "ch6-o04", "type": "output", "tags": ["元组", "转换"],
     "q": "下面这段代码输出什么？",
     "code": "print(list((1, 2, 3)))", "answer": "[1, 2, 3]",
     "explain": "list() 把元组转换成列表。"},
    {"id": "ch6-o05", "type": "output", "tags": ["元组", "解包"],
     "q": "下面这段代码输出什么？",
     "code": "a, b = (3, 5)\nprint(a + b)", "answer": "8",
     "explain": "元组解包：a 得到 3，b 得到 5，3 + 5 = 8。"},
    {"id": "ch6-o06", "type": "output", "tags": ["元组", "方法"],
     "q": "下面这段代码输出什么？",
     "code": "t = (1, 2, 2, 3)\nprint(len(t), t.count(2))", "answer": "4 2",
     "explain": "元组共有 4 个元素；元素 2 出现了两次。"},
    {"id": "ch6-o07", "type": "output", "tags": ["元组", "单元素"],
     "q": "下面这段代码输出什么？",
     "code": "x = (\"x\")\nprint(type(x).__name__)", "answer": "str",
     "explain": "没有逗号的 (\"x\") 只是加了括号的字符串，类型是 str，不是 tuple。"},
    {"id": "ch6-o08", "type": "output", "tags": ["元组", "统计"],
     "q": "下面这段代码输出什么？",
     "code": "t = (5, 2, 8)\nprint(max(t), min(t), sum(t))", "answer": "8 2 15",
     "explain": "max 最大 8、min 最小 2、sum 求和 15。"},
    # ---------------- 填空题 ----------------
    {"id": "ch6-f01", "type": "fill", "tags": ["元组", "单元素"],
     "q": "把 ___ 补完整，定义一个只含元素 5 的元组。",
     "code": "t = (5___)\nprint(t)\nprint(type(t).__name__)", "answer": ",", "out": "(5,)\ntuple",
     "explain": "单元素元组必须在元素后面加逗号；少了逗号，t 就只是数字 5。"},
    {"id": "ch6-f02", "type": "fill", "tags": ["元组", "转换"],
     "q": "把 ___ 补完整，把列表转换成元组。",
     "code": "t = ___([1, 2, 3])\nprint(t)", "answer": "tuple", "out": "(1, 2, 3)",
     "explain": "tuple() 把列表转换成元组。"},
    {"id": "ch6-f03", "type": "fill", "tags": ["元组", "转换"],
     "q": "把 ___ 补完整，把元组转换成列表。",
     "code": "a = ___((1, 2, 3))\nprint(a)", "answer": "list", "out": "[1, 2, 3]",
     "explain": "list() 把元组转换成列表。"},
    {"id": "ch6-f04", "type": "fill", "tags": ["元组", "方法"],
     "q": "把 ___ 补完整，统计 \"a\" 在元组里出现了几次。",
     "code": "t = (\"a\", \"b\", \"a\", \"a\")\nprint(t.___(\"a\"))", "answer": "count", "out": "3",
     "explain": "count(值) 返回该值在元组中出现的次数，\"a\" 出现了 3 次。"},
    {"id": "ch6-f05", "type": "fill", "tags": ["字符串", "split"],
     "q": "把 ___ 补完整，把字符串按空格拆成列表。",
     "code": "s = \"red green blue\"\nprint(s.___())", "answer": "split",
     "out": "['red', 'green', 'blue']",
     "explain": "split() 不写分隔符时默认按空白拆分字符串，返回列表。"},
    {"id": "ch6-f06", "type": "fill", "tags": ["元组", "解包"],
     "q": "把 ___ 补完整，用解包取出元组里的两个数。",
     "code": "point = (3, 4)\nx, ___ = point\nprint(x + y)", "answer": "y", "out": "7",
     "explain": "解包让 x 得到 3、y 得到 4，x + y = 7。"},
    # ---------------- 补充选择题 ----------------
    {"id": "ch6-q11", "type": "choice", "tags": ["元组", "语法"],
     "q": "下面哪一句定义的是元组？",
     "options": ["t = 1, 2, 3", "t = [1, 2, 3]", "t = {1, 2, 3}", "t = \"1, 2, 3\""],
     "answer": 0,
     "explain": "元组也可以不写圆括号，直接用逗号把多个数据隔开，t = 1, 2, 3 就是元组；"
                "[ ] 是列表，{ } 是集合，\"1, 2, 3\" 是字符串。"},
    {"id": "ch6-q12", "type": "choice", "tags": ["元组", "切片"],
     "q": "t = (1, 2, 3, 4)，t[::-1] 的结果是？",
     "options": ["(4, 3, 2, 1)", "(1, 2, 3, 4)", "[4, 3, 2, 1]", "报错"], "answer": 0,
     "explain": "步长为 -1 时从后往前取，元组被倒过来，结果仍然是元组 (4, 3, 2, 1)。"},
    {"id": "ch6-q13", "type": "choice", "tags": ["元组", "成员"],
     "q": "t = (\"a\", \"b\", \"c\")，\"b\" in t 的结果是？",
     "options": ["True", "False", "1", "报错"], "answer": 0,
     "explain": "in 用来判断元素在不在元组里，\"b\" 在里面，所以结果是 True。"},
    {"id": "ch6-q14", "type": "choice", "tags": ["元组", "重复"],
     "q": "t = (1, 2)，t * 2 的结果是？",
     "options": ["(1, 2, 1, 2)", "(1, 2, 2)", "(2, 4)", "报错"], "answer": 0,
     "explain": "元组用 * 重复，t * 2 把 (1, 2) 连着重复两遍，结果是 (1, 2, 1, 2)。"},
    {"id": "ch6-q15", "type": "choice", "tags": ["字符串", "split"],
     "q": "s = \"红,黄,蓝\"，s.split(\",\") 的结果是？",
     "options": ["['红', '黄', '蓝']", "['红,黄,蓝']", "('红', '黄', '蓝')", "['红黄蓝']"],
     "answer": 0,
     "explain": "split(分隔符) 按指定的逗号把字符串拆开，返回列表 ['红', '黄', '蓝']。"},
    {"id": "ch6-q16", "type": "choice", "tags": ["元组", "解包"],
     "q": "遍历由元组组成的列表 pairs = [(\"a\", 1), (\"b\", 2)]，下面哪种写法能一次取出两项？",
     "options": ["for x, y in pairs:", "for x in y in pairs:", "for (x, y) of pairs:",
                 "for x, y at pairs:"], "answer": 0,
     "explain": "对于 “由元组组成的列表”，可以在 for 后面直接写两个变量来解包："
                "for x, y in pairs:，每轮 x 得到元组第一个元素，y 得到第二个。"},
    # ---------------- 补充读代码写输出 ----------------
    {"id": "ch6-o09", "type": "output", "tags": ["元组", "切片"],
     "q": "下面这段代码输出什么？",
     "code": "t = (10, 20, 30, 40, 50)\nprint(t[1::2])", "answer": "(20, 40)",
     "explain": "从下标 1 开始，步长 2 取元素，取到下标 1、3，即 (20, 40)。"},
    {"id": "ch6-o10", "type": "output", "tags": ["元组", "方法"],
     "q": "下面这段代码输出什么？",
     "code": "t = (\"a\", \"b\", \"a\", \"c\")\nprint(\"b\" in t, \"d\" in t)\nprint(t.index(\"a\"))",
     "answer": "True False\n0",
     "explain": "in 判断元素是否存在，\"b\" 在、\"d\" 不在；index(\"a\") 返回第一次出现的下标 0。"},
    {"id": "ch6-o11", "type": "output", "tags": ["元组", "解包"],
     "q": "下面这段代码输出什么？",
     "code": "pairs = [(\"松饼\", \"红茶\"), (\"三明治\", \"咖啡\")]\n"
             "for snack, drink in pairs:\n    print(snack, drink)",
     "answer": "松饼 红茶\n三明治 咖啡",
     "explain": "pairs 里每个元素都是二元组，for 每次解包出一个二元组，"
                "snack 拿到糕点、drink 拿到饮料，再一起打印。"},
    {"id": "ch6-o12", "type": "output", "tags": ["字符串", "转换"],
     "q": "下面这段代码输出什么？",
     "code": "s = \"2024,12,25\"\nparts = s.split(\",\")\nprint(parts)\nprint(tuple(parts))",
     "answer": "['2024', '12', '25']\n('2024', '12', '25')",
     "explain": "split(\",\") 按逗号拆成列表；再用 tuple() 把列表转换成元组，"
                "元素不变，只是外面的括号变成圆括号。"},
    {"id": "ch6-o13", "type": "output", "tags": ["列表", "统计"],
     "q": "运动会报名表如下，下面这段代码输出什么？",
     "code": "signups = [[\"张三\", \"男\", 100, 200],\n"
             "           [\"李四\", \"女\", 3000],\n"
             "           [\"王五\", \"男\", 3000, 200, 100],\n"
             "           [\"赵六\", \"女\", 200]]\n"
             "print(sum(1 for row in signups if len(row) - 2 >= 2))\n"
             "print([row[0] for row in signups if row[1] == \"女\"])\n"
             "print([row[0] for row in signups if 3000 in row])",
     "answer": "2\n['李四', '赵六']\n['李四', '王五']",
     "explain": "每个子列表前两项是姓名和性别，后面的都是报名项目。"
                "len(row) - 2 是报名项目数，张三（2 项）和王五（3 项）符合；"
                "row[1] == \"女\" 筛出李四、赵六；3000 in row 筛出报了 3000m 的李四、王五。"},
    {"id": "ch6-o14", "type": "output", "tags": ["元组", "筛选"],
     "q": "下面这段代码输出什么？",
     "code": "nums = [1001, 1003, 1009, 1010, 1011]\n"
             "primes = (2, 3, 5, 7)\n"
             "result = []\n"
             "for n in nums:\n"
             "    ok = True\n"
             "    for p in primes:\n"
             "        if n % p == 0:\n"
             "            ok = False\n"
             "            break\n"
             "    if ok:\n"
             "        result.append(n)\n"
             "print(result)",
     "answer": "[1003, 1009]",
     "explain": "primes 用元组保存 10 以内素数 2、3、5、7。对每个数逐个试除："
                "1001 能被 7 整除，1010 能被 2 整除，1011 能被 3 整除，"
                "只有 1003 和 1009 不能被其中任何一个整除。"},
    # ---------------- 补充填空题 ----------------
    {"id": "ch6-f07", "type": "fill", "tags": ["元组", "方法"],
     "q": "把 ___ 补完整，找出 \"c\" 第一次出现的下标。",
     "code": "t = (\"a\", \"b\", \"c\", \"c\")\nprint(t.___(\"c\"))", "answer": "index",
     "out": "2",
     "explain": "index(值) 返回该值第一次出现的下标；\"c\" 第一次出现在下标 2。"},
    {"id": "ch6-f08", "type": "fill", "tags": ["元组", "成员"],
     "q": "把 ___ 补完整，判断 5 是否不在元组里。",
     "code": "t = (1, 2, 3)\nprint(2 in t, 5 ___ t)", "answer": "not in",
     "out": "True True",
     "explain": "not in 表示“不在里面”；5 不在 t 里，所以 5 not in t 是 True。"
                "2 in t 也是 True，两个结果合起来打印 True True。"},
    {"id": "ch6-f09", "type": "fill", "tags": ["字符串", "split"],
     "q": "把 ___ 补完整，按逗号拆分这个字符串。",
     "code": "s = \"红,黄,蓝\"\nprint(s.___(\",\"))", "answer": "split",
     "out": "['红', '黄', '蓝']",
     "explain": "split(\",\") 按逗号拆分，得到列表 ['红', '黄', '蓝']。"},
    {"id": "ch6-f10", "type": "fill", "tags": ["元组", "解包"],
     "q": "把 ___ 补完整，在 for 里解包每个二元组。",
     "code": "pairs = [(\"松饼\", \"红茶\"), (\"三明治\", \"咖啡\")]\n"
             "for snack, ___ in pairs:\n    print(snack, drink)",
     "answer": "drink", "out": "松饼 红茶\n三明治 咖啡",
     "explain": "for 后面写两个变量，逐个解包列表里的二元组：snack 拿第一个、"
                "drink 拿第二个；下面打印时正好用到 drink。"},
    {"id": "ch6-f11", "type": "fill", "tags": ["字符串", "Homework"],
     "q": "把 ___ 补完整，找出句子中最长的单词并输出它的长度。",
     "code": "sentence = \"Python is fun to learn\"\n"
             "longest = max(sentence.split(), key=___)\n"
             "print(len(longest))", "answer": "len", "out": "6",
     "explain": "split() 先把句子拆成单词列表，max(..., key=len) 按长度比较，"
                "取出最长的 \"Python\"，长度是 6。"},
]
