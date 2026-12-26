# -*- coding: utf-8 -*-
"""第 2 章：变量与简单数据类型（内容来自老师 PPT Chapter 2，重写成中文要点）。"""

CHAPTER = {
    "id": 2,
    "title": "变量与简单数据类型",
    "title_en": "Variables and Simple Data Types",
    "ready": True,
    "sections": [
        {
            "h": "变量 = 贴在值上的标签",
            "p": "message = \"Hello Python world!\" 是赋值：把值贴到名字上。"
                 "Python 不用声明类型，同一个名字随时可以指向新值（这就是“变量”）。",
            "code": "message = \"Hello Python world!\"\nprint(message)\nmessage = \"Hello Python Crash Course world!\"\nprint(message)",
        },
        {
            "h": "变量命名规则",
            "p": "只能包含字母、数字、下划线；不能以数字开头；不能有空格（用下划线分隔）；"
                 "区分大小写；不能用关键字（if、for、class…）；名字要简短又说明含义，"
                 "建议用英文而不是拼音；慎用小写 l 和大写 O（像数字 1 和 0）。",
        },
        {
            "h": "字符串与引号",
            "p": "字符串就是引号里的一串字符。单引号、双引号都行；三个引号可以跨行。"
                 "字符串里面要用和外面不同的引号，否则会报 SyntaxError。",
            "code": "print('Hello Python world!')\nprint(\"Hello Python world!\")\nprint(\"\"\"第一行\n第二行\"\"\")",
        },
        {
            "h": "字符串方法：改大小写",
            "p": "name.title() 每个单词首字母大写；upper() 全大写；lower() 全小写。"
                 "方法后面必须带括号。这些方法并不修改原字符串，而是返回一个新字符串。",
            "code": "name = \"ada lovelace\"\nprint(name.title())\nprint(name.upper())\nprint(name.lower())",
        },
        {
            "h": "f-string：在字符串里放值",
            "p": "f\"...{表达式}...\"：大括号里可以放变量、运算、函数调用。"
                 "前面的 f 不能少，大括号必须成对。",
            "code": "first = \"ada\"\nlast = \"lovelace\"\nfull = f\"{first} {last}\"\nprint(full)\nprint(f\"{2 + 3} apples\")",
        },
        {
            "h": "空白：\\t、\\n 和 strip()",
            "p": "\\t 是制表符，\\n 是换行。字符串前后多余的空格用 strip() 去掉（lstrip 去左边、rstrip 去右边）；"
                 "strip() 不会去掉中间的空格。",
            "code": "print(\"Python\\tRust\")\nprint(\"Python\\nRust\")\nprint(\"  hi  \".strip() + \"!\")",
        },
        {
            "h": "去掉前缀和后缀",
            "p": "removeprefix() 去掉开头的一段，removesuffix() 去掉结尾的一段（Python 3.9+）。"
                 "没有这段就原样返回。",
            "code": "url = \"https://www.ituring.com.cn\"\nprint(url.removeprefix(\"https://\"))\nname = \"python_note.tex\"\nprint(name.removesuffix(\".tex\"))",
        },
        {
            "h": "数字：int 和 float",
            "p": "int 是整数，float 是小数。+ - * / 是四则运算；// 是整除（往下取整）；** 是乘方。"
                 "/ 的结果永远是 float。大数字可以写下划线 1_000_000（Python 会忽略下划线）。",
            "code": "print(2 ** 3)\nprint(5 / 6)\nprint(5 // 6)\nprint(7 // 2)\nprint(1_000_000)",
        },
        {
            "h": "布尔值与多重赋值",
            "p": "True / False 表示真/假，首字母大写。x, y, z = 0, 0, 0 可以一行给多个变量赋值。"
                 "常量（值始终不变的量）习惯上全部用大写字母，比如 MAX_CONNECTIONS，这是约定，不是强制。",
            "code": "print(True)\nprint(False)\nx, y, z = 0, 0, 0\nprint(x, y, z)",
        },
        {
            "h": "注释",
            "p": "# 开头的部分到行尾都是注释，Python 会忽略它。注释用来说明“这段代码要做什么”。",
            "code": "# 下面这行会打印问候语\nprint(\"Hello Python people!\")",
        },
        {
            "h": "常见错误",
            "p": "NameError：变量名拼错或还没赋值就用；SyntaxError：引号、括号没配对，"
                 "或用中文标点；TypeError：字符串和数字直接运算，比如 \"18\" + 1。",
        },
    ],
    "examples": [
        {
            "title": "改大小写：title / upper / lower",
            "code": "name = \"ada lovelace\"\nprint(name.title())\nprint(name.upper())\nprint(name.lower())",
            "note": "原变量 name 没变，打印的是方法返回的新字符串。",
        },
        {
            "title": "f-string：把表达式的值放进句子",
            "code": "age = 18\nprint(f\"我今年 {age} 岁，明年 {age + 1} 岁\")",
            "note": "大括号里的 age + 1 会先算出来。",
        },
        {
            "title": "strip()：去掉两头空白",
            "code": "text = \"  hello  \"\nprint(\"[\" + text.strip() + \"]\")",
            "note": "len(text.strip()) 是 5，但 len(text) 是 9。",
        },
        {
            "title": "removeprefix / removesuffix",
            "code": "filename = \"python_note.tex\"\nprint(filename.removesuffix(\".tex\"))\nprint(\"https://example.com\".removeprefix(\"https://\"))",
            "note": "只去开头/结尾，中间的不会动。",
        },
        {
            "title": "数字运算",
            "code": "print(2 ** 3, 5 / 6, 5 // 6)\nprint(7 // 2, 7 % 2)\nprint(1_000_000 + 1)",
            "note": "/ 得小数，// 得整数（往下取整），% 得余数。",
        },
        {
            "title": "字符串的 + 和 *",
            "code": "print(\"Hello\" + \" iTuring\")\nprint(\"Hello \" * 2)",
            "note": "+ 拼接，* 重复。",
        },
        {
            "title": "三引号可以换行",
            "code": "print(\"\"\"第一行\n第二行\n第三行\"\"\")",
            "note": "三引号里的换行会原样输出。",
        },
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch2-q01", "type": "choice", "tags": ["变量", "命名"],
     "q": "下面哪个是合法的 Python 变量名？",
     "options": ["1message", "message_1", "message 1", "message!"], "answer": 1,
     "explain": "变量名只能由字母、数字、下划线组成，不能以数字开头，也不能有空格或感叹号。"},
    {"id": "ch2-q02", "type": "choice", "tags": ["字符串", "方法"],
     "q": "name = \"ada lovelace\"，那么 name.title() 的结果是？",
     "options": ["ada lovelace", "Ada Lovelace", "ADA LOVELACE", "Ada lovelace"], "answer": 1,
     "explain": "title() 让每个单词的首字母大写。"},
    {"id": "ch2-q03", "type": "choice", "tags": ["字符串", "方法"],
     "q": "把字符串里的字母全部变成小写，用哪个方法？",
     "options": ["lower()", "lower", "tolower()", "small()"], "answer": 0,
     "explain": "lower() 全小写、upper() 全大写、title() 每个单词首字母大写。括号不能省。"},
    {"id": "ch2-q04", "type": "choice", "tags": ["字符串", "f-string"],
     "q": "下面哪个是正确的 f-string 写法？（变量名是 name）",
     "options": ["f\"Hello, {name}!\"", "\"Hello, {name}!\"", "f\"Hello, name!\"", "\"Hello, \" + name + \"!\""],
     "answer": 0,
     "explain": "f 开头，变量放在大括号里。第 4 个是字符串拼接，不是 f-string。"},
    {"id": "ch2-q05", "type": "choice", "tags": ["字符串", "空白"],
     "q": "\"  hi  \".strip() 的结果是？",
     "options": ["\"hi\"", "\"  hi\"", "\"hi  \"", "\"  hi  \""], "answer": 0,
     "explain": "strip() 去掉两头空白。lstrip 只去左边，rstrip 只去右边。"},
    {"id": "ch2-q06", "type": "choice", "tags": ["数字", "整除"],
     "q": "7 // 2 的值是？",
     "options": ["3", "3.5", "4", "2"], "answer": 0,
     "explain": "// 是整除，结果是整数。7 / 2 才是 3.5。"},
    {"id": "ch2-q07", "type": "choice", "tags": ["数字", "浮点"],
     "q": "print(5 / 2) 输出什么？",
     "options": ["2", "2.5", "3", "2.0"], "answer": 1,
     "explain": "Python 3 里 / 的结果永远是 float。"},
    {"id": "ch2-q08", "type": "choice", "tags": ["数字", "乘方"],
     "q": "2 ** 3 的值是？",
     "options": ["6", "8", "9", "5"], "answer": 1,
     "explain": "** 是乘方，2 ** 3 = 2×2×2 = 8。2 * 3 才是 6。"},
    {"id": "ch2-q09", "type": "choice", "tags": ["注释"],
     "q": "Python 里用哪个符号写注释？",
     "options": ["//", "#", "/* */", "--"], "answer": 1,
     "explain": "# 后面的内容到行尾都会被忽略。//、/* */ 是别的语言的注释。"},
    {"id": "ch2-q10", "type": "choice", "tags": ["字符串", "运算"],
     "q": "print(\"ab\" * 2) 输出什么？",
     "options": ["abab", "ab ab", "ab2", "ab"], "answer": 0,
     "explain": "字符串 * 整数 表示重复。字符串 + 字符串 表示拼接。"},
    {"id": "ch2-q11", "type": "choice", "tags": ["变量", "常量"],
     "q": "按 Python 的约定，常量应该怎么起名？",
     "options": ["max_connections", "MAX_CONNECTIONS", "MaxConnections", "maxConnections"], "answer": 1,
     "explain": "常量习惯全部用大写字母（约定，不是强制）。"},
    {"id": "ch2-q12", "type": "choice", "tags": ["变量", "命名"],
     "q": "变量名 Name 和 name 是同一个变量吗？",
     "options": ["是同一个", "不是，Python 区分大小写", "只在函数里区分", "取决于有没有赋值"], "answer": 1,
     "explain": "Python 区分大小写：Name 和 name 是两个不同的变量。"},
    {"id": "ch2-q13", "type": "choice", "tags": ["变量"],
     "q": "下面哪一行会报 NameError？",
     "options": ["mssage = \"hi\"", "print(mssage)", "print(\"hi\")", "mssage = \"hi\"\nprint(mssage)"],
     "answer": 1,
     "explain": "print 里的 mssage 没有赋值过（拼错了），所以报 NameError: name 'mssage' is not defined。"},
    # ---------------- 读代码写输出 ----------------
    {"id": "ch2-o01", "type": "output", "tags": ["字符串", "拼接"],
     "q": "下面这段代码输出什么？", "code": "print(\"Hello\" + \" \" + \"World\")", "answer": "Hello World",
     "explain": "+ 把三个字符串拼在一起。"},
    {"id": "ch2-o02", "type": "output", "tags": ["字符串", "方法"],
     "q": "下面这段代码输出什么？", "code": "name = \"ada lovelace\"\nprint(name.title())", "answer": "Ada Lovelace",
     "explain": "title() 让每个单词的首字母大写。"},
    {"id": "ch2-o03", "type": "output", "tags": ["字符串", "f-string"],
     "q": "下面这段代码输出什么？", "code": "print(f\"{2 + 3} apples\")", "answer": "5 apples",
     "explain": "f-string 的大括号里先算 2 + 3 = 5。"},
    {"id": "ch2-o04", "type": "output", "tags": ["字符串", "空白"],
     "q": "下面这段代码输出什么？", "code": "print(\" Hi \".strip() + \"!\")", "answer": "Hi!",
     "explain": "strip() 去掉两头的空格，再拼接一个感叹号。"},
    {"id": "ch2-o05", "type": "output", "tags": ["数字", "浮点"],
     "q": "下面这段代码输出什么？", "code": "print(7 / 2)", "answer": "3.5",
     "explain": "/ 的结果是 float。"},
    {"id": "ch2-o06", "type": "output", "tags": ["数字", "整除"],
     "q": "下面这段代码输出什么？", "code": "print(7 // 2, 7 % 2)", "answer": "3 1",
     "explain": "// 得整数商 3，% 得余数 1。"},
    {"id": "ch2-o07", "type": "output", "tags": ["变量", "字符串"],
     "q": "下面这段代码输出什么？", "code": "v = \"hi\"\nv = v.upper()\nprint(v)", "answer": "HI",
     "explain": "upper() 返回新字符串，再赋给 v。"},
    {"id": "ch2-o08", "type": "output", "tags": ["字符串", "removeprefix"],
     "q": "下面这段代码输出什么？",
     "code": "url = \"https://x.com\"\nprint(url.removeprefix(\"https://\"))", "answer": "x.com",
     "explain": "去掉开头那段 https://。"},
    {"id": "ch2-o09", "type": "output", "tags": ["字符串", "转义"],
     "q": "下面这段代码输出什么？（写结果时，中间是一个 Tab 符）",
     "code": "print(\"a\\tb\")", "answer": "a\tb",
     "explain": "\\t 是制表符。"},
    {"id": "ch2-o10", "type": "output", "tags": ["数字", "运算"],
     "q": "下面这段代码输出什么？", "code": "print(2 ** 3, 5 // 2, 5 / 2)", "answer": "8 2 2.5",
     "explain": "** 乘方、// 整除、/ 普通除法。print 用空格分隔多个值。"},
    {"id": "ch2-o11", "type": "output", "tags": ["字符串", "运算"],
     "q": "下面这段代码输出什么？", "code": "print(\"Python\" * 2)", "answer": "PythonPython",
     "explain": "字符串重复两次。"},
    {"id": "ch2-o12", "type": "output", "tags": ["变量"],
     "q": "下面这段代码输出什么？", "code": "x, y = 1, 2\nx, y = y, x\nprint(x, y)", "answer": "2 1",
     "explain": "右边的值先算好，再一次性赋给左边的变量，所以交换成功。"},
]
