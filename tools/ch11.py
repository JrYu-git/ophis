# -*- coding: utf-8 -*-
"""第 11 章：文件与异常（内容来自老师 PPT Chapter 11 File and Exceptions）。"""

CHAPTER = {
    "id": 11,
    "title": "文件与异常",
    "title_en": "File and Exceptions",
    "ready": True,
    "sections": [
        {
            "h": "文件、目录与路径",
            "p": "文件由主文件名和扩展名组成，中间用点隔开，例如 scores.txt。"
                 "文件保存的位置叫路径：从盘符（或 /）开始写的是绝对路径；从当前工作目录（cwd）开始写的是相对路径。"
                 "os.getcwd() 查看当前目录，os.chdir(路径) 改变当前目录；"
                 "os.path.basename 取文件名，os.path.splitext 分出主文件名和扩展名。"
                 "路径字符串里反斜杠要写两个（或直接写正斜杠），例如 \"F:\\\\documents\\\\python\"。",
            "code": "import os\n\n"
                    "print(os.path.splitext(\"scores.txt\"))\n"
                    "print(os.path.basename(\"python/data.txt\"))\n"
                    "print(os.path.isabs(\"data.txt\"), os.path.isabs(\"/tmp/data.txt\"))",
        },
        {
            "h": "open：r / w / a 三种模式",
            "p": "文件操作一般分三步：打开文件 → 读或者写 → 关闭文件。"
                 "文件对象 = open(文件路径, 模式字符)。"
                 "r 只读（默认模式，文件不存在会报 FileNotFoundError）；"
                 "w 只写，文件不存在就新建，存在就把原内容清空、从头覆盖；"
                 "a 追加，文件不存在就新建，存在就从文档末尾接着写。"
                 "写完记得 close()，否则内容可能还留在内存里没写到磁盘。",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"data.txt\")\n\n"
                    "f = open(p, \"w\", encoding=\"utf-8\")\n"
                    "f.write(\"第一行\\n\")\n"
                    "f.close()\n\n"
                    "f = open(p, \"a\", encoding=\"utf-8\")\n"
                    "f.write(\"第二行\\n\")\n"
                    "f.close()\n\n"
                    "f = open(p, \"r\", encoding=\"utf-8\")\n"
                    "text = f.read()\n"
                    "f.close()\n"
                    "print(repr(text))",
        },
        {
            "h": "写文件：write 与 writelines",
            "p": "write(字符串) 把字符串写到文件当前插入点，返回写入的字符数；"
                 "writelines(字符串序列) 一次写入多个字符串。"
                 "两者都不会自动加换行或分隔符——要换行、要制表符，得自己在字符串里写 \\n 和 \\t。",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"poem.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    n = f.write(\"飞雪连天射白鹿\")\n"
                    "    print(\"write 返回：\", n)\n"
                    "    f.writelines([\"笑书神侠倚碧鸳\\t\", \"横批：越女剑\\n\"])\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.read())",
        },
        {
            "h": "读文件：read / readline / readlines",
            "p": "read() 读出文件全部内容，返回一个字符串；"
                 "readline() 每次读当前一行，返回一个字符串（保留行尾的 \\n），到文件末尾返回空字符串；"
                 "readlines() 读出全部内容，返回列表，每一行是列表的一个元素（也保留 \\n）。"
                 "read(n)、readline(n) 可以只读前 n 个字符。",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"data.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"第一行\\n第二行\\n第三行\\n\")\n\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(\"read():\", repr(f.read()))\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(\"readline():\", repr(f.readline()))\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(\"readlines():\", f.readlines())",
        },
        {
            "h": "seek 和 tell：移动读写位置",
            "p": "文件对象有一个“读写位置”。tell() 查看当前位置（从 0 开始数）；"
                 "seek(位置) 把位置移过去：seek(0) 回到开头，seek(4) 跳到第 4 个字符前。"
                 "文本模式下最好跳到 0 或 tell() 记下的位置，避免按字节计算时被中文占的字节数弄错。",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"abc.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"abcdef\")\n\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.read(2))\n"
                    "    print(\"位置：\", f.tell())\n"
                    "    f.seek(0)\n"
                    "    print(f.read(3))\n"
                    "    f.seek(4)\n"
                    "    print(f.read())",
        },
        {
            "h": "with open：自动关闭文件",
            "p": "with open(...) as f: 把文件交给 with 管理，缩进块结束时系统会自动调用 close() 关闭文件。"
                 "即使块里发生异常，也会自动关闭。以后写文件优先用 with，比手动 close() 更不容易忘。",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"note.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"hello\")\n"
                    "print(\"with 结束后 f.closed =\", f.closed)\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.read())\n"
                    "print(\"with 结束后 f.closed =\", f.closed)",
        },
        {
            "h": "CSV 文件：csv 模块",
            "p": "CSV（Comma-Separated Values，逗号分隔值）是用逗号等简单字符分隔的纯文本表格，"
                 "一行一条记录，第一行通常放字段名。"
                 "用 csv.reader(f) 迭代，每次得到一行（列表，元素都是字符串）；"
                 "用 csv.writer(f).writerow(列表) 写一行，writerows(嵌套列表) 一次写多行。"
                 "写 CSV 时打开文件加 newline=''，避免记录之间多出空行；读写中文加 encoding='utf-8'。",
            "code": "import csv, os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"stu.csv\")\n"
                    "rows = [[\"姓名\", \"性别\", \"年龄\"],\n"
                    "        [\"李明\", \"男\", \"19\"],\n"
                    "        [\"杨柳\", \"女\", \"18\"]]\n"
                    "with open(p, \"w\", encoding=\"utf-8\", newline=\"\") as f:\n"
                    "    writer = csv.writer(f)\n"
                    "    writer.writerows(rows)\n"
                    "with open(p, encoding=\"utf-8\", newline=\"\") as f:\n"
                    "    for row in csv.reader(f):\n"
                    "        print(row)",
        },
        {
            "h": "异常处理：try / except / else / finally",
            "p": "异常会打断程序的正常执行。把可能出错的代码放进 try："
                 "发生异常且类型匹配时执行对应 except 分支；"
                 "try 里没发生异常时执行 else 分支；"
                 "无论有没有异常，finally 分支都会执行。"
                 "一个 try 后面可以写多个 except，分别处理不同类型的异常。",
            "code": "try:\n"
                    "    n = int(\"12\")\n"
                    "except ValueError:\n"
                    "    print(\"转换失败\")\n"
                    "else:\n"
                    "    print(\"转换成功：\", n)\n"
                    "finally:\n"
                    "    print(\"finally 总会执行\")\n\n"
                    "try:\n"
                    "    n = int(\"abc\")\n"
                    "except ValueError:\n"
                    "    print(\"转换失败\")\n"
                    "else:\n"
                    "    print(\"转换成功：\", n)\n"
                    "finally:\n"
                    "    print(\"finally 总会执行\")",
        },
        {
            "h": "常见异常",
            "p": "ZeroDivisionError：除数为 0；IndexError：列表等序列的下标越界；"
                 "KeyError：字典里没有这个键；ValueError：值的类型对但内容不对（如 int('abc')）；"
                 "FileNotFoundError：要打开的文件不存在；TypeError：类型不匹配（如 'a' + 1）。",
            "code": "try:\n"
                    "    print(1 / 0)\n"
                    "except ZeroDivisionError:\n"
                    "    print(\"ZeroDivisionError：除数不能为 0\")\n\n"
                    "try:\n"
                    "    a = [1, 2, 3]\n"
                    "    print(a[5])\n"
                    "except IndexError:\n"
                    "    print(\"IndexError：下标超出范围\")\n\n"
                    "try:\n"
                    "    d = {\"a\": 1}\n"
                    "    print(d[\"b\"])\n"
                    "except KeyError:\n"
                    "    print(\"KeyError：字典里没有这个键\")\n\n"
                    "try:\n"
                    "    int(\"abc\")\n"
                    "except ValueError:\n"
                    "    print(\"ValueError：不能转换成整数\")",
        },
        {
            "h": "文件不存在：捕获 FileNotFoundError",
            "p": "以 r 模式打开不存在的文件会抛出 FileNotFoundError"
                 "（旧教材常写作 IOError，IOError 是 OSError 的别名）。"
                 "把 open 放进 try 里，捕获后给出提示，程序就不会直接崩掉；"
                 "也可以用 os.path.exists(路径) 先判断文件在不在。",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"data2.txt\")\n\n"
                    "try:\n"
                    "    with open(p, \"r\", encoding=\"utf-8\") as f:\n"
                    "        print(f.read())\n"
                    "except FileNotFoundError:\n"
                    "    print(\"文件不存在，请先创建文件\")\n\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"现在文件有了\\n\")\n\n"
                    "try:\n"
                    "    with open(p, \"r\", encoding=\"utf-8\") as f:\n"
                    "        print(f.read(), end=\"\")\n"
                    "except FileNotFoundError:\n"
                    "    print(\"文件不存在，请先创建文件\")",
        },
    ],
    "examples": [
        {
            "title": "写文件再读回来",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"note.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"第一行\\n\")\n"
                    "    f.write(\"第二行\\n\")\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.read(), end=\"\")",
            "note": "w 模式新建文件并写入；再以 r 模式（不写模式就是 r）打开就能读回原样。",
        },
        {
            "title": "readline 和 readlines",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"poem.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"飞雪连天射白鹿\\n笑书神侠倚碧鸳\\n\")\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.readline().strip())\n"
                    "    print(f.readline().strip())\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.readlines())",
            "note": "readline() 一次读一行，print 前用 strip() 去掉行尾换行；"
                    "readlines() 一次读成列表，列表元素的字符串里带着 \\n。",
        },
        {
            "title": "seek：读一部分再回到开头",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"abc.txt\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
                    "    f.write(\"abcdef\")\n"
                    "with open(p, encoding=\"utf-8\") as f:\n"
                    "    print(f.read(2))\n"
                    "    print(f.tell())\n"
                    "    f.seek(0)\n"
                    "    print(f.read())\n"
                    "    f.seek(2)\n"
                    "    print(f.read(3))",
            "note": "tell() 是当前位置，seek(0) 回到开头，seek(2) 跳到第 2 个字符前。",
        },
        {
            "title": "除零：try / except / else / finally",
            "code": "def divide(a, b):\n"
                    "    try:\n"
                    "        result = a / b\n"
                    "    except ZeroDivisionError:\n"
                    "        print(\"除数不能为 0\")\n"
                    "    else:\n"
                    "        print(\"结果是\", result)\n"
                    "    finally:\n"
                    "        print(\"计算结束\")\n\n"
                    "divide(10, 2)\n"
                    "divide(10, 0)",
            "note": "没有异常时执行 else；有异常时执行 except；两种情况下 finally 都执行。",
        },
        {
            "title": "文件不存在时给出提示",
            "code": "import os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"data2.txt\")\n"
                    "try:\n"
                    "    with open(p, \"r\", encoding=\"utf-8\") as f:\n"
                    "        print(f.read())\n"
                    "except FileNotFoundError:\n"
                    "    print(\"文件不存在，请先创建文件\")",
            "note": "对应 PPT 例 7-2：读文件前先把 open 放进 try，文件不存在也不会让程序崩掉。",
        },
        {
            "title": "CSV 卡片的读写",
            "code": "import csv, os, tempfile\n\n"
                    "p = os.path.join(tempfile.mkdtemp(), \"stu.csv\")\n"
                    "with open(p, \"w\", encoding=\"utf-8\", newline=\"\") as f:\n"
                    "    w = csv.writer(f)\n"
                    "    w.writerow([\"姓名\", \"性别\", \"年龄\"])\n"
                    "    w.writerow([\"李明\", \"男\", \"19\"])\n"
                    "    w.writerows([[\"杨柳\", \"女\", \"18\"], [\"张一凡\", \"男\", \"18\"]])\n"
                    "with open(p, encoding=\"utf-8\", newline=\"\") as f:\n"
                    "    for row in csv.reader(f):\n"
                    "        print(row)",
            "note": "writerow 写一行，writerows 写多行；读出来每一行都是一个列表。"
                    "newline='' 防止记录之间多出空行。",
        },
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch11-q01", "type": "choice", "tags": ["文件", "open", "模式"],
     "q": "用 open(p, \"w\") 打开一个已经存在的文件，会发生什么？",
     "options": ["保留原内容，在末尾继续写", "清空原内容，从头开始写", "只能读不能写", "直接报错"],
     "answer": 1,
     "explain": "w 模式会把文件清空再从头写；想在末尾继续写要用 a 模式。"},
    {"id": "ch11-q02", "type": "choice", "tags": ["文件", "open", "模式"],
     "q": "想在文件末尾追加内容（不覆盖原来已有的内容），应该用哪个模式？",
     "options": ["\"r\"", "\"w\"", "\"a\"", "\"b\""],
     "answer": 2,
     "explain": "a 是追加（append）模式，文件不存在会新建，存在就从末尾接着写。"},
    {"id": "ch11-q03", "type": "choice", "tags": ["文件", "read"],
     "q": "f.read() 的返回值是什么？",
     "options": ["一个列表，每行一个元素", "一个字符串，包含文件全部内容", "文件的第一行", "文件的字符个数"],
     "answer": 1,
     "explain": "read() 把整个文件读成一个字符串，换行符也在里面；readlines() 才返回列表。"},
    {"id": "ch11-q04", "type": "choice", "tags": ["文件", "readlines"],
     "q": "f.readlines() 的返回值是什么？",
     "options": ["整个文件拼成的一个字符串", "一个列表，每一行是一个元素（保留 \\n）", "一个字典，键是行号", "一个整数，表示行数"],
     "answer": 1,
     "explain": "readlines() 返回列表，每行一个元素，行尾的换行符会保留在元素字符串里。"},
    {"id": "ch11-q05", "type": "choice", "tags": ["文件", "readline"],
     "q": "连续调用两次 f.readline() 会怎样？",
     "options": ["两次都返回文件全部内容", "第一次返回第一行，第二次返回第二行", "每次都返回同一个字符", "第二次一定报错"],
     "answer": 1,
     "explain": "readline() 每调用一次读一行，并且读写位置往后移；到文件末尾会返回空字符串。"},
    {"id": "ch11-q06", "type": "choice", "tags": ["文件", "write"],
     "q": "f.write(\"abc\") 的返回值是什么？",
     "options": ["None", "True", "写入的字符数 3", "文件对象本身"],
     "answer": 2,
     "explain": "write() 返回实际写入的字符数，PPT 里连续写两个 7 字字符串都回显 7。"},
    {"id": "ch11-q07", "type": "choice", "tags": ["文件", "with"],
     "q": "用 with open(...) as f: 读文件，主要好处是？",
     "options": ["缩进块结束后会自动关闭文件", "不需要指定模式", "会自动创建目录", "读写速度更快"],
     "answer": 0,
     "explain": "with 会在块结束时自动调用 close()，即使块里出错也会关，不用手动 close。"},
    {"id": "ch11-q08", "type": "choice", "tags": ["文件", "seek"],
     "q": "f.seek(0) 的作用是？",
     "options": ["删除第一行", "把读写位置移回文件开头", "把读写位置移到文件末尾", "关闭文件"],
     "answer": 1,
     "explain": "seek(位置) 移动读写位置，0 就是文件开头；移到末尾是 seek(0, 2)。"},
    {"id": "ch11-q09", "type": "choice", "tags": ["异常", "else", "try"],
     "q": "try / except / else 中，else 分支什么时候执行？",
     "options": ["try 中发生异常时", "try 中没发生异常时", "无论有没有异常都执行", "永远不会执行"],
     "answer": 1,
     "explain": "try 里没出异常 → 执行 else；出了异常 → 执行匹配的 except，else 不执行。"},
    {"id": "ch11-q10", "type": "choice", "tags": ["异常", "finally"],
     "q": "finally 分支什么时候执行？",
     "options": ["只有发生异常时", "只有没发生异常时", "无论有没有异常都会执行", "只有同时写了 else 才执行"],
     "answer": 2,
     "explain": "finally 总会执行（常用来做收尾、关闭资源），它和有没有异常无关。"},
    {"id": "ch11-q11", "type": "choice", "tags": ["异常", "ZeroDivisionError"],
     "q": "Python 中执行 1 / 0 会抛出哪种异常？",
     "options": ["ValueError", "ZeroDivisionError", "IndexError", "KeyError"],
     "answer": 1,
     "explain": "除数为 0 时抛出 ZeroDivisionError，PPT 例 7-1 就是捕获它。"},
    {"id": "ch11-q12", "type": "choice", "tags": ["异常", "FileNotFoundError"],
     "q": "以 r 模式打开一个不存在的文件，会抛出哪种异常？",
     "options": ["FileNotFoundError", "ValueError", "KeyError", "IndexError"],
     "answer": 0,
     "explain": "文件不存在会抛出 FileNotFoundError（旧教材常写 IOError）。"},
    {"id": "ch11-q13", "type": "choice", "tags": ["异常", "ValueError"],
     "q": "执行 int(\"abc\") 会抛出哪种异常？",
     "options": ["IndexError", "ZeroDivisionError", "ValueError", "KeyError"],
     "answer": 2,
     "explain": "字符串不能转成整数，抛出 ValueError。"},
    {"id": "ch11-q14", "type": "choice", "tags": ["异常", "IndexError"],
     "q": "a = [1, 2, 3] 时，a[5] 会抛出哪种异常？",
     "options": ["KeyError", "ValueError", "ZeroDivisionError", "IndexError"],
     "answer": 3,
     "explain": "列表下标超出范围抛出 IndexError。"},
    {"id": "ch11-q15", "type": "choice", "tags": ["异常", "KeyError"],
     "q": "d = {\"a\": 1} 时，d[\"b\"] 会抛出哪种异常？",
     "options": ["KeyError", "IndexError", "ValueError", "FileNotFoundError"],
     "answer": 0,
     "explain": "字典里没有这个键，抛出 KeyError；不确定有没有键时可以用 d.get(\"b\")。"},
    # ---------------- 读代码写输出 ----------------
    {"id": "ch11-o01", "type": "output", "tags": ["文件", "write", "read"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"hello\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.read())",
     "answer": "hello",
     "explain": "w 模式写入 hello，再以默认的 r 模式读出来，原样输出。"},
    {"id": "ch11-o02", "type": "output", "tags": ["文件", "readline"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"one\\ntwo\\nthree\\n\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.readline().strip())\n"
             "    print(f.readline().strip())",
     "answer": "one\ntwo",
     "explain": "readline() 每次读一行，strip() 去掉行尾换行，所以输出两行 one 和 two。"},
    {"id": "ch11-o03", "type": "output", "tags": ["文件", "readlines"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"A\\nB\\n\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.readlines())",
     "answer": "['A\\n', 'B\\n']",
     "explain": "readlines() 返回列表，每个元素是一行且保留 \\n；print 列表时显示的是字符串的 repr。"},
    {"id": "ch11-o04", "type": "output", "tags": ["文件", "seek"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"abcdef\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    f.read(2)\n"
             "    f.seek(0)\n"
             "    print(f.read(3))",
     "answer": "abc",
     "explain": "先读 2 个字符，seek(0) 回到开头，再读 3 个字符得到 abc。"},
    {"id": "ch11-o05", "type": "output", "tags": ["文件", "write", "writelines"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    print(f.write(\"abc\"))\n"
             "    f.writelines([\"de\", \"f\\n\"])\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.read(), end=\"\")",
     "answer": "3\nabcdef",
     "explain": "write 返回写入的字符数 3；writelines 把 de 和 f\\n 接着写，不自动加分隔符，最终是 abcdef。"},
    {"id": "ch11-o06", "type": "output", "tags": ["异常", "ZeroDivisionError", "finally"],
     "q": "下面这段代码输出什么？",
     "code": "try:\n"
             "    print(1 / 0)\n"
             "except ZeroDivisionError:\n"
             "    print(\"不能除以 0\")\n"
             "finally:\n"
             "    print(\"结束\")",
     "answer": "不能除以 0\n结束",
     "explain": "1 / 0 抛 ZeroDivisionError，被 except 捕获；finally 不管有没有异常都会执行。"},
    {"id": "ch11-o07", "type": "output", "tags": ["异常", "ValueError", "else"],
     "q": "下面这段代码输出什么？",
     "code": "try:\n"
             "    n = int(\"abc\")\n"
             "except ValueError:\n"
             "    print(\"转换失败\")\n"
             "else:\n"
             "    print(\"转换成功\")\n"
             "finally:\n"
             "    print(\"done\")",
     "answer": "转换失败\ndone",
     "explain": "int(\"abc\") 抛 ValueError，else 不执行，finally 照样执行。"},
    {"id": "ch11-o08", "type": "output", "tags": ["异常", "FileNotFoundError"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"nope.txt\")\n"
             "try:\n"
             "    open(p, encoding=\"utf-8\")\n"
             "except FileNotFoundError:\n"
             "    print(\"没有这个文件\")",
     "answer": "没有这个文件",
     "explain": "nope.txt 没有创建，以 r 模式打开抛 FileNotFoundError，被 except 捕获。"},
    {"id": "ch11-o09", "type": "output", "tags": ["异常", "IndexError", "KeyError"],
     "q": "下面这段代码输出什么？",
     "code": "try:\n"
             "    print([1, 2, 3][3])\n"
             "except IndexError:\n"
             "    print(\"越界\")\n"
             "try:\n"
             "    print({\"a\": 1}[\"b\"])\n"
             "except KeyError:\n"
             "    print(\"没有这个键\")",
     "answer": "越界\n没有这个键",
     "explain": "下标 3 超出 [1, 2, 3] 的范围抛 IndexError；字典没有键 b 抛 KeyError，各被对应的 except 捕获。"},
    {"id": "ch11-o10", "type": "output", "tags": ["文件", "open", "模式"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"A\")\n"
             "with open(p, \"a\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"B\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"C\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.read())",
     "answer": "C",
     "explain": "w 写 A，a 追加 B 得到 AB，第二次 w 会清空原内容再写 C，所以最后只有 C。"},
    {"id": "ch11-o11", "type": "output", "tags": ["文件", "with"],
     "q": "下面这段代码输出什么？",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"hi\")\n"
             "print(f.closed)\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    text = f.read()\n"
             "print(f.closed, text)",
     "answer": "True\nTrue hi",
     "explain": "with 块结束时自动关闭文件，所以 f.closed 是 True；文件里写的是 hi。"},
    # ---------------- 填空 ----------------
    {"id": "ch11-f01", "type": "fill", "tags": ["文件", "readlines"],
     "q": "把 ___ 补完整，让程序读出所有行并统计行数。",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"one\\ntwo\\nthree\\n\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    lines = f.___()\n"
             "print(len(lines))\n"
             "print(lines[0].strip())",
     "answer": "readlines", "out": "3\none",
     "explain": "readlines() 返回列表，一个元素一行，len(lines) 就是 3。"},
    {"id": "ch11-f02", "type": "fill", "tags": ["文件", "open", "模式"],
     "q": "把 ___ 补完整（只填模式字母），让第二次写入追加在 A 后面而不是覆盖它。",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"A\\n\")\n"
             "with open(p, \"___\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"B\\n\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.read(), end=\"\")",
     "answer": "a", "out": "A\nB",
     "explain": "a（append）模式在文件末尾追加，原内容 A 不会被清掉。"},
    {"id": "ch11-f03", "type": "fill", "tags": ["异常", "IndexError"],
     "q": "把 ___ 补完整（填异常类名），让程序捕获下标越界的错误。",
     "code": "try:\n"
             "    print([1, 2, 3][5])\n"
             "except ___:\n"
             "    print(\"越界了\")",
     "answer": "IndexError", "out": "越界了",
     "explain": "列表下标超出范围抛 IndexError。"},
    {"id": "ch11-f04", "type": "fill", "tags": ["文件", "seek"],
     "q": "把 ___ 补完整（填方法名），让读写位置回到文件开头后再读。",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"abcdef\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    f.___(0)\n"
             "    print(f.read(3))",
     "answer": "seek", "out": "abc",
     "explain": "seek(0) 把读写位置移到开头，接着 read(3) 读到 abc。"},
    {"id": "ch11-f05", "type": "fill", "tags": ["异常", "ValueError"],
     "q": "把 ___ 补完整（填异常类名），让程序捕获 int(\"abc\") 的转换错误。",
     "code": "try:\n"
             "    n = int(\"abc\")\n"
             "except ___:\n"
             "    print(\"不是整数\")\n"
             "else:\n"
             "    print(\"是整数\")",
     "answer": "ValueError", "out": "不是整数",
     "explain": "int(\"abc\") 抛 ValueError；出了异常就不执行 else，只走 except 分支。"},
    {"id": "ch11-f06", "type": "fill", "tags": ["文件", "read"],
     "q": "把 ___ 补完整（填方法名），让程序读出整个文件的内容。",
     "code": "import os, tempfile\n\n"
             "p = os.path.join(tempfile.mkdtemp(), \"a.txt\")\n"
             "with open(p, \"w\", encoding=\"utf-8\") as f:\n"
             "    f.write(\"hello\")\n"
             "with open(p, encoding=\"utf-8\") as f:\n"
             "    print(f.___())",
     "answer": "read", "out": "hello",
     "explain": "read() 把文件全部内容读成一个字符串。"},
]
