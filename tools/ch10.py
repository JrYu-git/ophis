# -*- coding: utf-8 -*-
"""第 10 章：递归与综合应用（含 PPT 里的变量作用域 Variable Scope）。"""

CHAPTER = {
    "id": 10,
    "title": "递归与综合应用",
    "title_en": "Recursive Functions and Integrated Applications",
    "ready": True,
    "sections": [
        {
            "h": "局部变量：出了函数就访问不到",
            "p": "在函数内部赋值的变量是局部变量，作用域只在函数内部。函数执行完它就消失，"
                 "在函数外面直接 print(x) 会抛出 NameError。",
            "code": "def f():\n    x = 5\n    print(\"函数内 x =\", x)\n\nf()\n"
                    "try:\n    print(x)\nexcept NameError:\n    print(\"函数外访问 x：NameError\")",
        },
        {
            "h": "全局变量：函数外面的 x，函数里面也能读",
            "p": "在函数外（模块最外层）赋值的变量是全局变量，整个文件都看得见。"
                 "函数里可以直接读它；函数外部的 x 和函数里同名的局部变量是分开管的。",
            "code": "x = 100\n\ndef f():\n    print(\"f 里读到全局 x =\", x)\n\nf()\n"
                    "print(\"函数外 x =\", x)",
        },
        {
            "h": "同名变量：局部优先，屏蔽全局",
            "p": "局部变量和全局变量同名时，函数内部优先用局部变量，它把全局变量屏蔽了。"
                 "PPT 里的例子：f 内部 x = 5、f 外部 x = 10，打印出来就是 5 和 10。",
            "code": "x = 10\n\ndef f():\n    x = 5\n    print(\"f 内部：x =\", x)\n    return x * x\n\n"
                    "print(\"f() =\", f())\nprint(\"f 外部：x =\", x)",
        },
        {
            "h": "global：在函数里改全局变量",
            "p": "函数里直接给 x 赋值只会创建局部变量。要改外面的全局变量，必须在函数体里先写 "
                 "global x，之后对 x 的赋值改的就是全局那个 x。忘了写 global 却又在赋值前读 x，"
                 "会得到 UnboundLocalError。",
            "code": "x = 10\n\ndef f():\n    global x\n    x = 5\n    print(\"f 内部：x =\", x)\n"
                    "    return x * x\n\nprint(\"f() =\", f())\nprint(\"f 外部：x =\", x)\n\n"
                    "def g():\n    try:\n        x = x + 1\n    except UnboundLocalError:\n"
                    "        print(\"没写 global 就在函数里赋值：UnboundLocalError\")\n\ng()",
        },
        {
            "h": "递归：函数自己调用自己",
            "p": "函数可以调用自己，这就是递归。每个递归函数都要有两部分：终止条件（什么时候不再递归、"
                 "直接返回值）和递归步骤（把第 n 步化成第 n-1 步）。阶乘的递归步骤是 "
                 "n! = n × (n-1)!，终止条件是 n == 1。",
            "code": "def fact(n):\n    if n == 1:\n        return 1\n    return n * fact(n - 1)\n\n"
                    "for i in range(1, 6):\n    print(f\"{i}! = {fact(i)}\")",
        },
        {
            "h": "递归：斐波那契数列",
            "p": "斐波那契数列 1, 1, 2, 3, 5, 8 …：第 1、2 项都是 1，之后每一项是前两项之和。"
                 "终止条件 n == 1 或 n == 2，递归步骤 fibo(n-1) + fibo(n-2)。"
                 "这种写法会重复计算，n 大了很慢。",
            "code": "def fibo(n):\n    if n == 1 or n == 2:\n        return 1\n"
                    "    return fibo(n - 1) + fibo(n - 2)\n\n"
                    "for i in range(1, 11):\n    print(fibo(i), end=\" \")\nprint()",
        },
        {
            "h": "递归：最大公约数（欧几里得算法）",
            "p": "欧几里得算法：gcd(a, b) = gcd(b, a % b)。终止条件是 b == 0，此时 a 就是最大公约数；"
                 "每次取余 b 都会变小，最终变成 0。",
            "code": "def gcd(a, b):\n    if b == 0:\n        return a\n    return gcd(b, a % b)\n\n"
                    "print(\"gcd(12, 24) =\", gcd(12, 24))\nprint(\"gcd(48, 24) =\", gcd(48, 24))\n"
                    "print(\"gcd(15, 11) =\", gcd(15, 11))\nprint(\"gcd(15, 35) =\", gcd(15, 35))",
        },
        {
            "h": "综合：任意多个数，求平均值和大于平均值的数",
            "p": "形参前写 *（如 *nums），函数就能接收任意多个位置参数，函数内 nums 是一个元组。"
                 "先求平均值，再把大于平均值的数挑出来，和平均值一起组成元组返回。",
            "code": "def above_average(*nums):\n    avg = sum(nums) / len(nums)\n"
                    "    above = tuple(x for x in nums if x > avg)\n    return (avg,) + above\n\n"
                    "print(above_average(1, 2, 3, 4, 5))\nprint(above_average(60, 75, 90))",
        },
        {
            "h": "综合：提取首字母缩略词",
            "p": "把短语用 split() 拆成单词，取每个单词的首字母、转成大写，再用 join 拼起来。"
                 "“very important person” 的缩略词就是 “VIP”。",
            "code": "def acronym(phrase):\n    letters = [w[0].upper() for w in phrase.split()]\n"
                    "    return \"\".join(letters)\n\n"
                    "print(acronym(\"very important person\"))\nprint(acronym(\"python review\"))",
        },
        {
            "h": "综合：用字典统计学生成绩",
            "p": "字典的键是学号，值是 [语文, 数学, 英语] 成绩列表。sum(marks) 求总分，"
                 "除以 len(marks) 求平均分；要筛选或排序，就先拿到成绩列表再做判断和排序。",
            "code": "scores = {\n    \"01\": [67, 88, 45],\n    \"02\": [97, 68, 85],\n"
                    "    \"03\": [97, 98, 95],\n    \"04\": [67, 48, 45],\n    \"05\": [82, 58, 75],\n"
                    "    \"06\": [96, 49, 65],\n}\n\n"
                    "for sid, marks in scores.items():\n    total = sum(marks)\n"
                    "    print(sid, \"总分\", total, \"平均分\", round(total / len(marks), 2))",
        },
    ],
    "examples": [
        {
            "title": "递归求阶乘",
            "code": "def fact(n):\n    if n == 1:\n        return 1\n    return n * fact(n - 1)\n\n"
                    "print(fact(6))\nprint(fact(7))",
            "note": "fact(6) = 720，fact(7) = 5040。终止条件 n == 1 让递归停下来，递归步骤把 n! 化成 "
                    "n × (n-1)!。",
        },
        {
            "title": "斐波那契前 12 项",
            "code": "def fibo(n):\n    if n <= 2:\n        return 1\n"
                    "    return fibo(n - 1) + fibo(n - 2)\n\n"
                    "print([fibo(i) for i in range(1, 13)])",
            "note": "第 1、2 项都是 1。fibo(n) 会重复算很多次同样的项，n 越大越慢，所以这里只求到第 12 项。",
        },
        {
            "title": "递归求数列 1, 1, 1, 3, 5, 9, 17, 31 … 的前 20 项",
            "code": "def seq(n):\n    if n <= 3:\n        return 1\n"
                    "    return seq(n - 1) + seq(n - 2) + seq(n - 3)\n\n"
                    "print([seq(i) for i in range(1, 21)])",
            "note": "作业第 2 题。观察数列：每一项等于前三项之和，所以 n ≤ 3 时返回 1，"
                    "否则返回前三项之和。",
        },
        {
            "title": "最大公约数：几组数一起试",
            "code": "def gcd(a, b):\n    if b == 0:\n        return a\n    return gcd(b, a % b)\n\n"
                    "for pair in [(12, 24), (48, 24), (15, 11), (15, 35), (1071, 462)]:\n"
                    "    print(pair, \"->\", gcd(*pair))",
            "note": "gcd(1071, 462) = 21。每递归一次 (a, b) 就变成 (b, a % b)，b 变成 0 时立刻结束。",
        },
        {
            "title": "打字测试：计算准确率",
            "code": "origin = \"recursion\"\nfor user in [\"recursion\", \"recursiom\", \"recurs\", \"rECURSION\"]:\n"
                    "    if len(user) != len(origin):\n        print(user, \"-> 长度不一致，请重新输入\")\n"
                    "        continue\n"
                    "    right = sum(1 for a, b in zip(origin, user) if a == b)\n"
                    "    print(user, \"-> %.1f%%\" % (right / len(origin) * 100))",
            "note": "PPT 里用 input() 让小明现场输入，这里把输入直接写成列表，逻辑一样：先比长度，"
                    "长度不等就重新输入；长度相等再用 zip 逐位比较，准确率 = 正确个数 ÷ 总个数。"
                    "注意区分大小写。",
        },
        {
            "title": "词频统计：出现次数最多的 5 个词",
            "code": "text = \"I have a dream today! I have a dream that one day every valley shall be exalted.\"\n"
                    "text = text.lower()\nfor ch in \"!.,;:\\\"'\":\n    text = text.replace(ch, \"\")\n"
                    "words = [w for w in text.split() if w not in "
                    "(\"a\", \"the\", \"of\", \"and\", \"to\", \"i\", \"one\")]\n"
                    "freq = {}\nfor w in words:\n    freq[w] = freq.get(w, 0) + 1\n"
                    "top = sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))[:5]\n"
                    "for w, c in top:\n    print(w, c)",
            "note": "PPT 里用的是《我有一个梦想》一整段英文，这里只取第一句，方法相同：先 lower() "
                    "统一小写，再去掉标点，再用 split() 分词；用字典的 get() 计数，最后按出现次数从多到少"
                    "排序（次数相同按字母顺序，保证结果固定）。",
        },
        {
            "title": "学生成绩字典：筛选、平均分、按总分排序",
            "code": "scores = {\n    \"01\": [67, 88, 45],\n    \"02\": [97, 68, 85],\n"
                    "    \"03\": [97, 98, 95],\n    \"04\": [67, 48, 45],\n    \"05\": [82, 58, 75],\n"
                    "    \"06\": [96, 49, 65],\n}\n\n"
                    "def all_pass(scores):\n"
                    "    return [sid for sid, marks in scores.items() "
                    "if all(m >= 85 for m in marks)]\n\n"
                    "def averages(scores):\n"
                    "    return {sid: round(sum(marks) / len(marks), 2) "
                    "for sid, marks in scores.items()}\n\n"
                    "def by_total(scores):\n"
                    "    return sorted(scores, key=lambda sid: sum(scores[sid]))\n\n"
                    "print(all_pass(scores))\nprint(averages(scores))\nprint(by_total(scores))",
            "note": "老师留的第 1 题。all() 判断列表里每个成绩都满足条件；字典推导式一次算出所有学号"
                    "的平均分；sorted 的 key 函数返回该学号的总分，所以按总分升序。"
                    "结果：全科 ≥ 85 的是 ['03']，按总分升序是 ['04', '01', '06', '05', '02', '03']。",
        },
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch10-q01", "type": "choice", "tags": ["作用域", "局部变量"],
     "q": "函数内部赋值的变量 x，在函数外面直接 print(x) 会怎样？",
     "options": ["输出 0", "输出 None", "抛出 NameError（x 未定义）", "自动变成全局变量"], "answer": 2,
     "explain": "函数内赋值的 x 是局部变量，作用域只在函数内，出了函数就访问不到，所以抛 NameError。"},
    {"id": "ch10-q02", "type": "choice", "tags": ["作用域", "同名变量"],
     "q": "x = 10 是全局变量；函数 f 内部先写 x = 5。f 里面的 print(x) 输出什么？",
     "options": ["10", "5", "15", "报错"], "answer": 1,
     "explain": "局部变量和全局变量同名时，函数内局部优先，局部变量屏蔽全局变量，所以是 5。"},
    {"id": "ch10-q03", "type": "choice", "tags": ["global", "作用域"],
     "q": "在函数里想给全局变量重新赋值，要用哪个关键字？",
     "options": ["local", "extern", "global", "nonlocal"], "answer": 2,
     "explain": "在函数体里先写 global x，声明 x 是全局变量，之后对 x 的赋值才会改到外面的 x。"
                "local / extern 不是 Python 关键字；nonlocal 用于嵌套函数里的外层局部变量。"},
    {"id": "ch10-q04", "type": "choice", "tags": ["作用域", "global"],
     "q": "函数里对 x 赋值但没写 global，会发生什么？",
     "options": ["修改全局 x", "在函数里创建一个同名局部变量", "语法错误，无法运行", "把全局 x 删除"],
     "answer": 1,
     "explain": "不带 global 的赋值会创建局部变量，它屏蔽同名的全局变量，外面的 x 不变。"},
    {"id": "ch10-q05", "type": "choice", "tags": ["递归", "终止条件"],
     "q": "每个递归函数必须包含哪两部分？",
     "options": ["循环和判断", "终止条件和递归步骤", "全局变量和局部变量", "参数和返回值"], "answer": 1,
     "explain": "终止条件决定何时停止并直接返回；递归步骤把第 n 步化到第 n-1 步。"},
    {"id": "ch10-q06", "type": "choice", "tags": ["递归", "阶乘"],
     "q": "用递归函数 fact(n) 求阶乘，终止条件 n == 1 时要返回什么？",
     "options": ["返回 0", "返回 1", "返回 n", "返回 None"], "answer": 1,
     "explain": "1! = 1。如果返回 0，后面的结果乘出来就全是 0。"},
    {"id": "ch10-q07", "type": "choice", "tags": ["递归", "阶乘"],
     "q": "按 PPT 的递归写法 fact(n) = n * fact(n-1)，fact(5) 等于？",
     "options": ["24", "120", "60", "720"], "answer": 1,
     "explain": "5 × 4 × 3 × 2 × 1 = 120。"},
    {"id": "ch10-q08", "type": "choice", "tags": ["递归", "斐波那契"],
     "q": "斐波那契数列从 1, 1 开始，后面每项是前两项之和。第 6 项是？",
     "options": ["5", "8", "13", "6"], "answer": 1,
     "explain": "1, 1, 2, 3, 5, 8 —— 第 6 项是 8。"},
    {"id": "ch10-q09", "type": "choice", "tags": ["递归", "最大公约数"],
     "q": "欧几里得算法 gcd(a, b) = gcd(b, a % b)，它的终止条件是什么？",
     "options": ["a == 0", "b == 0", "a == b", "a % b == 1"], "answer": 1,
     "explain": "b 变成 0 时，a 就是最大公约数。"},
    {"id": "ch10-q10", "type": "choice", "tags": ["递归", "终止条件"],
     "q": "递归函数忘了写终止条件，运行时通常会发生什么？",
     "options": ["自动停止", "程序一直算下去，不会报错", "RecursionError（递归深度超限）", "返回 None"],
     "answer": 2,
     "explain": "递归一直往下调用，超过 Python 的递归深度上限就会抛 RecursionError，所以一定要有终止条件。"},
    {"id": "ch10-q11", "type": "choice", "tags": ["递归", "效率"],
     "q": "用递归 fibo(n) = fibo(n-1) + fibo(n-2) 求第 n 项，n 变大后为什么很慢？",
     "options": ["因为 Python 不能递归", "因为同一个 fibo(k) 被重复算了很多次",
                 "因为加法的次数太多", "因为要排序"], "answer": 1,
     "explain": "例如算 fibo(5) 要分别算 fibo(4) 和 fibo(3)，而 fibo(3) 在 fibo(4) 里又算了一遍，"
                "重复计算呈指数增长。"},
    {"id": "ch10-q12", "type": "choice", "tags": ["作用域", "代码块"],
     "q": "Python 里，在 if / for 语句块里赋值的变量，出了这个 if / for 还能访问吗？",
     "options": ["不能，if/for 也有独立作用域",
                 "能，if/for 不会产生新的作用域，变量仍属于所在函数（或全局）",
                 "只有 for 可以", "只有 if 可以"], "answer": 1,
     "explain": "Python 的作用域单位是函数、类、模块，不是 if/for 代码块。所以在函数里 if 分支赋值的变量，"
                "函数里其他地方也能用。"},
    {"id": "ch10-q13", "type": "choice", "tags": ["作用域", "global"],
     "q": "全局有 x = 10，函数里写 x = x + 1（没写 global），会发生什么？",
     "options": ["全局 x 变成 11", "抛出 UnboundLocalError", "x 是 10", "抛出 SyntaxError"], "answer": 1,
     "explain": "函数里出现对 x 的赋值，Python 就把 x 当作局部变量；执行 x + 1 时局部变量还没赋值，"
                "所以抛 UnboundLocalError。想改全局变量要先写 global x。"},
    {"id": "ch10-q14", "type": "choice", "tags": ["综合", "字典"],
     "q": "用字典统计单词出现次数时，freq[w] = freq.get(w, 0) + 1 里的 get(w, 0) 是什么意思？",
     "options": ["取字典第 0 个元素",
                 "w 在字典里就返回它的值，不在就返回 0（不报 KeyError）",
                 "把 w 的值设为 0", "删除 w"], "answer": 1,
     "explain": "dict.get(key, default)：键存在就返回对应的值，不存在就返回 default（这里 0），"
                "所以第一次见到的单词也能从 0 开始计数。"},
    # ---------------- 读代码写输出 ----------------
    {"id": "ch10-o01", "type": "output", "tags": ["作用域", "全局变量"],
     "q": "下面这段代码输出什么？",
     "code": "x = 100\n\ndef f():\n    print(x)\n\nf()\nprint(x)",
     "answer": "100\n100",
     "explain": "x 在函数外赋值，是全局变量，函数里可以直接读；函数没有给 x 赋值，所以不会创建局部变量。"},
    {"id": "ch10-o02", "type": "output", "tags": ["作用域", "同名变量"],
     "q": "下面这段代码输出什么？",
     "code": "x = 10\n\ndef f():\n    x = 5\n    print(x)\n    return x * x\n\nprint(f())\nprint(x)",
     "answer": "5\n25\n10",
     "explain": "函数里的 x 是局部变量，屏蔽了全局的 x；return 后外面打印的仍是全局的 x = 10。"},
    {"id": "ch10-o03", "type": "output", "tags": ["作用域", "global"],
     "q": "下面这段代码输出什么？",
     "code": "x = 10\n\ndef f():\n    global x\n    x = 5\n    return x * x\n\nprint(f())\nprint(x)",
     "answer": "25\n5",
     "explain": "global x 声明 x 是全局变量，函数里的 x = 5 改的是外面的 x，所以函数外也变成 5。"},
    {"id": "ch10-o04", "type": "output", "tags": ["递归", "阶乘"],
     "q": "下面这段代码输出什么？",
     "code": "def fact(n):\n    if n == 1:\n        return 1\n    return n * fact(n - 1)\n\nprint(fact(5))",
     "answer": "120",
     "explain": "5 × 4 × 3 × 2 × 1 = 120。"},
    {"id": "ch10-o05", "type": "output", "tags": ["递归", "斐波那契"],
     "q": "下面这段代码输出什么？",
     "code": "def fibo(n):\n    if n == 1 or n == 2:\n        return 1\n"
             "    return fibo(n - 1) + fibo(n - 2)\n\n"
             "print([fibo(i) for i in range(1, 9)])",
     "answer": "[1, 1, 2, 3, 5, 8, 13, 21]",
     "explain": "前 8 项：第 1、2 项是 1，之后每项是前两项之和。"},
    {"id": "ch10-o06", "type": "output", "tags": ["递归", "最大公约数"],
     "q": "下面这段代码输出什么？",
     "code": "def gcd(a, b):\n    if b == 0:\n        return a\n    return gcd(b, a % b)\n\n"
             "print(gcd(12, 24), gcd(48, 24), gcd(15, 11), gcd(15, 35))",
     "answer": "12 24 1 5",
     "explain": "print 用逗号分隔多个值，默认用空格隔开。gcd(15, 11) = 1，因为 15 和 11 互质。"},
    {"id": "ch10-o07", "type": "output", "tags": ["递归", "数列"],
     "q": "下面这段代码输出什么？",
     "code": "def t(n):\n    if n <= 3:\n        return 1\n"
             "    return t(n - 1) + t(n - 2) + t(n - 3)\n\nprint(t(8), t(9))",
     "answer": "31 57",
     "explain": "数列 1, 1, 1, 3, 5, 9, 17, 31, 57 …，每项是前三项之和：t(8) = 31，t(9) = 57。"},
    {"id": "ch10-o08", "type": "output", "tags": ["综合", "字典"],
     "q": "下面这段代码输出什么？",
     "code": "scores = {\"01\": [67, 88, 45], \"02\": [97, 68, 85], \"03\": [97, 98, 95]}\n"
             "for sid, marks in scores.items():\n"
             "    print(sid, sum(marks), round(sum(marks) / len(marks), 2))",
     "answer": "01 200 66.67\n02 250 83.33\n03 290 96.67",
     "explain": "items() 一次拿到学号和三门成绩。200/3 = 66.666…，保留两位小数是 66.67。"},
    {"id": "ch10-o09", "type": "output", "tags": ["综合", "缩略词"],
     "q": "下面这段代码输出什么？",
     "code": "def acronym(phrase):\n    return \"\".join(w[0].upper() for w in phrase.split())\n\n"
             "print(acronym(\"very important person\"))\n"
             "print(acronym(\"central processing unit\"))",
     "answer": "VIP\nCPU",
     "explain": "split() 拆词，w[0].upper() 取首字母并大写，join 把字母拼成一个字符串。"},
    # ---------------- 填空题 ----------------
    {"id": "ch10-f01", "type": "fill", "tags": ["递归", "阶乘"],
     "q": "把 ___ 补完整，让 fact(5) 输出 120。",
     "code": "def fact(n):\n    if n == 1:\n        return 1\n    return n * ___\n\nprint(fact(5))",
     "answer": ["fact(n - 1)", "fact(n-1)"], "out": "120",
     "explain": "递归步骤 n! = n × (n-1)!，参数必须比 n 小，问题才会一步步化到终止条件 n == 1。"},
    {"id": "ch10-f02", "type": "fill", "tags": ["作用域", "global"],
     "q": "在函数里改全局变量 x，把 ___ 补完整。",
     "code": "x = 10\n\ndef f():\n    ___ x\n    x = 5\n\nf()\nprint(x)",
     "answer": "global", "out": "5",
     "explain": "写 global x 后，函数里的 x = 5 改的是全局变量；不写的话只会创建局部变量，外面仍是 10。"},
    {"id": "ch10-f03", "type": "fill", "tags": ["递归", "斐波那契"],
     "q": "补上终止条件，让 fibo(7) 输出 13。",
     "code": "def fibo(n):\n    if n <= ___:\n        return 1\n"
             "    return fibo(n - 1) + fibo(n - 2)\n\nprint(fibo(7))",
     "answer": "2", "out": "13",
     "explain": "斐波那契第 1、2 项都是 1，所以 n ≤ 2 时直接返回 1，不再往下递归。"},
    {"id": "ch10-f04", "type": "fill", "tags": ["递归", "最大公约数"],
     "q": "补上欧几里得算法的递归步骤，让 gcd(84, 36) 输出 12。",
     "code": "def gcd(a, b):\n    if b == 0:\n        return a\n    return ___\n\nprint(gcd(84, 36))",
     "answer": ["gcd(b, a % b)", "gcd(b, a%b)"], "out": "12",
     "explain": "gcd(a, b) = gcd(b, a % b)，每次把第一个数换成 b、第二个数换成余数，直到 b 为 0。"},
    {"id": "ch10-f05", "type": "fill", "tags": ["综合", "字典"],
     "q": "补上字典计数的默认值，让 freq[\"apple\"] 输出 3。",
     "code": "words = [\"apple\", \"banana\", \"apple\", \"pear\", \"apple\"]\nfreq = {}\n"
             "for w in words:\n    freq[w] = freq.get(w, ___) + 1\nprint(freq[\"apple\"])",
     "answer": "0", "out": "3",
     "explain": "单词第一次出现时 get(w, 0) 返回 0，之后返回已有次数；这样不用先判断 w 在不在字典里。"},
    {"id": "ch10-f06", "type": "fill", "tags": ["综合", "缩略词"],
     "q": "补上拆词的部分，让 acronym(\"very important person\") 输出 VIP。",
     "code": "def acronym(phrase):\n    return \"\".join(w[0].upper() for w in ___)\n\n"
             "print(acronym(\"very important person\"))",
     "answer": "phrase.split()", "out": "VIP",
     "explain": "split() 按空白把短语拆成单词列表，再对每个单词取首字母 w[0] 并转大写。"},
    {"id": "ch10-f07", "type": "fill", "tags": ["综合", "多参数"],
     "q": "补上形参前的符号，让 total 能接收任意多个参数并输出 6。",
     "code": "def total(___nums):\n    return sum(nums)\n\nprint(total(1, 2, 3))",
     "answer": "*", "out": "6",
     "explain": "形参前加 *，就能把任意多个位置参数收进一个元组 nums，sum(nums) 再把它们加起来。"},
    # ---------------- 新增：选择题 ----------------
    {"id": "ch10-q15", "type": "choice", "tags": ["作用域", "形参"],
     "q": "全局有 x = 10，函数定义 def f(x): print(x)。调用 f(7) 时输出什么？",
     "options": ["7", "10", "17", "报错"], "answer": 0,
     "explain": "形参 x 也是局部变量，调用时被传入的 7 赋值；局部变量和全局变量同名时局部优先，"
                "所以输出 7，全局的 x 仍是 10。"},
    {"id": "ch10-q16", "type": "choice", "tags": ["综合", "词频"],
     "q": "统计英文文本的词频之前，先用 lower() 把文本统一成小写，主要是为什么？",
     "options": ["让程序跑得更快", "把 Dream 和 dream 当成同一个单词计数",
                 "去掉标点符号", "把单词按字母顺序排序"], "answer": 1,
     "explain": "Python 区分大小写，\"Dream\" 和 \"dream\" 会被当成两个不同的键；先 lower() 再分词，"
                "同一个词的不同大小写写法才能合并计数。"},
    {"id": "ch10-q17", "type": "choice", "tags": ["综合", "zip"],
     "q": "list(zip(\"ab\", \"xy\")) 的结果是什么？",
     "options": ["[\"a\", \"b\", \"x\", \"y\"]", "[(\"a\", \"x\"), (\"b\", \"y\")]",
                 "[\"ax\", \"by\"]", "报错"], "answer": 1,
     "explain": "zip 把两个序列相同位置的元素配成元组，a 配 x、b 配 y；打字测试里就是用 zip "
                "把原字符串和输入逐位对齐再比较。"},
    {"id": "ch10-q18", "type": "choice", "tags": ["综合", "筛选"],
     "q": "成绩表里 all(m >= 85 for m in marks) 什么时候为 True？",
     "options": ["只要有一门成绩 ≥ 85", "三门成绩全部 ≥ 85",
                 "三门成绩的平均分 ≥ 85", "成绩列表不为空"], "answer": 1,
     "explain": "all() 要求括号里每个结果都是 True，只要出现一门低于 85 就返回 False，"
                "所以它表示“每门成绩都 ≥ 85”。"},
    {"id": "ch10-q19", "type": "choice", "tags": ["递归", "形参"],
     "q": "递归求 fact(3) 时会依次调用 fact(3)、fact(2)、fact(1)。这三层调用里的形参 n 是同一个变量吗？",
     "options": ["是同一个变量，后一层会改掉前一层", "不是，每次函数调用都会创建自己独立的一份形参 n",
                 "只有 fact(1) 有自己的 n", "形参 n 是全局变量"], "answer": 1,
     "explain": "每调用一次函数就新建一个栈帧，形参和局部变量都是这次调用私有的；fact(3) 里的 n 一直是 3，"
                "fact(2) 里是 2，互不影响。"},
    {"id": "ch10-q20", "type": "choice", "tags": ["作用域", "global"],
     "q": "函数里只是读取全局变量 x 的值，不修改它，需不需要写 global x？",
     "options": ["必须先写 global x 才能读", "不需要，直接读就行",
                 "只有读整数时不需要", "只有函数没有参数时不需要"], "answer": 1,
     "explain": "只读全局变量不用写 global，Python 会沿作用域向外找到它；只有想在函数里给 x 重新赋值时，"
                "才需要先写 global x 声明改的是全局那个 x。"},
    {"id": "ch10-q21", "type": "choice", "tags": ["递归", "阶乘"],
     "q": "按 fact(n) = n * fact(n-1) 的写法递归求 fact(4)，一共会调用几次 fact（算上最外层那一次）？",
     "options": ["3 次", "4 次", "5 次", "24 次"], "answer": 1,
     "explain": "调用链是 fact(4) → fact(3) → fact(2) → fact(1)，fact(1) 触发终止条件不再往下调，"
                "所以共 4 次。"},
    # ---------------- 新增：读代码写输出 ----------------
    {"id": "ch10-o10", "type": "output", "tags": ["综合", "平均值"],
     "q": "下面这段代码输出什么？",
     "code": "def above_average(*nums):\n    avg = sum(nums) / len(nums)\n"
             "    above = tuple(x for x in nums if x > avg)\n    return (avg,) + above\n\n"
             "print(above_average(2, 4, 6, 8, 10))",
     "answer": "(6.0, 8, 10)",
     "explain": "平均值是 30 / 5 = 6.0；严格大于 6.0 的是 8 和 10。(avg,) 后面拼上这两个数，"
                "返回元组 (6.0, 8, 10)。"},
    {"id": "ch10-o11", "type": "output", "tags": ["综合", "打字测试"],
     "q": "下面这段代码输出什么？",
     "code": "origin = \"recursion\"\nuser = \"recursiom\"\n"
             "right = sum(1 for a, b in zip(origin, user) if a == b)\n"
             "print(\"%.1f%%\" % (right / len(origin) * 100))",
     "answer": "88.9%",
     "explain": "两个字符串长度都是 9，只有最后一位 n 和 m 不同，正确 8 位；8 / 9 × 100 ≈ 88.9，"
                "%.1f%% 保留一位小数并输出百分号。"},
    {"id": "ch10-o12", "type": "output", "tags": ["综合", "词频"],
     "q": "下面这段代码输出什么？",
     "code": "text = \"The cat and the hat! The cat sat.\"\ntext = text.lower()\n"
             "for ch in \"!.\":\n    text = text.replace(ch, \"\")\n"
             "words = [w for w in text.split() if w not in (\"the\", \"and\")]\n"
             "freq = {}\nfor w in words:\n    freq[w] = freq.get(w, 0) + 1\n"
             "top = sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))[:2]\n"
             "for w, c in top:\n    print(w, c)",
     "answer": "cat 2\nhat 1",
     "explain": "先统一小写、去掉 ! 和 .，剩下 the cat and the hat the cat sat；去掉 the、and 后是 "
                "cat、hat、cat、sat。cat 出现 2 次排第一，hat 和 sat 都是 1 次，按字母顺序 hat 排在前。"},
    {"id": "ch10-o13", "type": "output", "tags": ["综合", "作业"],
     "q": "下面这段代码输出什么？",
     "code": "scores = {\"01\": [67, 88, 45], \"02\": [97, 68, 85], "
             "\"03\": [97, 98, 95], \"04\": [67, 48, 45]}\n"
             "print([sid for sid, marks in scores.items() if all(m >= 85 for m in marks)])\n"
             "print(sorted(scores, key=lambda sid: sum(scores[sid])))",
     "answer": "['03']\n['04', '01', '02', '03']",
     "explain": "只有 03 的三门成绩 97、98、95 全部 ≥ 85。总分依次为 01:200、02:250、03:290、04:160，"
                "按总分升序是 04、01、02、03。"},
    {"id": "ch10-o14", "type": "output", "tags": ["global", "作用域"],
     "q": "下面这段代码输出什么？",
     "code": "count = 0\n\ndef add():\n    global count\n    count += 1\n\n"
             "def show():\n    print(count)\n\nadd()\nadd()\nshow()\nprint(count)",
     "answer": "2\n2",
     "explain": "add 里用 global count 改的是全局的 count，两次调用后变成 2；show 读的也是全局 count，"
                "外面打印的同样是这个 2。"},
    # ---------------- 新增：填空题 ----------------
    {"id": "ch10-f08", "type": "fill", "tags": ["综合", "平均值"],
     "q": "补上计算平均值需要的部分，让代码输出 (3.0, 4, 5)。",
     "code": "def above_average(*nums):\n    avg = sum(nums) / ___\n"
             "    above = tuple(x for x in nums if x > avg)\n    return (avg,) + above\n\n"
             "print(above_average(1, 2, 3, 4, 5))",
     "answer": "len(nums)", "out": "(3.0, 4, 5)",
     "explain": "平均值 = 总和 ÷ 个数，nums 是元组，个数是 len(nums)；15 / 5 = 3.0，"
                "大于 3.0 的是 4 和 5。"},
    {"id": "ch10-f09", "type": "fill", "tags": ["综合", "打字测试"],
     "q": "补上判断字符是否相同的条件，让代码输出 88.9%。",
     "code": "origin = \"recursion\"\nuser = \"recursiom\"\n"
             "right = sum(1 for a, b in zip(origin, user) if ___)\n"
             "print(\"%.1f%%\" % (right / len(origin) * 100))",
     "answer": ["a == b", "a==b"], "out": "88.9%",
     "explain": "zip 把两个字符串同一位置上的字符配成 (a, b)，只有 a == b 才算对。9 位里对了 8 位，"
                "所以准确率是 88.9%。"},
    {"id": "ch10-f10", "type": "fill", "tags": ["综合", "词频"],
     "q": "补上统一大小写的那一步，让代码输出 ('cat', 1)。",
     "code": "text = \"The Cat! The hat.\"\ntext = ___\n"
             "for ch in \"!.\":\n    text = text.replace(ch, \"\")\n"
             "words = [w for w in text.split() if w != \"the\"]\n"
             "freq = {}\nfor w in words:\n    freq[w] = freq.get(w, 0) + 1\n"
             "print(sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))[0])",
     "answer": "text.lower()", "out": "('cat', 1)",
     "explain": "text.lower() 把大写字母都转成小写，The 变成 the 后才能被 w != \"the\" 过滤掉；"
                "剩下 cat 和 hat 各出现 1 次，按字母顺序 cat 排在前。"},
    {"id": "ch10-f11", "type": "fill", "tags": ["递归", "斐波那契"],
     "q": "补上斐波那契的递归步骤，让 fibo(7) 输出 13。",
     "code": "def fibo(n):\n    if n <= 2:\n        return 1\n"
             "    return fibo(n - 1) + ___\n\nprint(fibo(7))",
     "answer": ["fibo(n - 2)", "fibo(n-2)"], "out": "13",
     "explain": "第 n 项等于前两项之和，所以递归步骤是 fibo(n - 1) + fibo(n - 2)；n ≤ 2 时直接返回 1。"},
    {"id": "ch10-f12", "type": "fill", "tags": ["综合", "排序"],
     "q": "补上 sorted 的 key 函数，让学生按总分升序排列。",
     "code": "scores = {\"01\": [67, 88, 45], \"02\": [97, 68, 85], "
             "\"03\": [97, 98, 95], \"04\": [67, 48, 45]}\n"
             "print(sorted(scores, key=lambda sid: ___))",
     "answer": "sum(scores[sid])", "out": "['04', '01', '02', '03']",
     "explain": "sorted 会依次把每个学号传给 key 函数，返回该学号的总分；按总分从小到大排，"
                "所以是 04、01、02、03。"},
]
