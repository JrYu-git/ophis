# -*- coding: utf-8 -*-
"""第 7 章：字典（内容来自老师 PPT Chapter 7 Dictionary）。"""

CHAPTER = {
    "id": 7,
    "title": "字典",
    "title_en": "Dictionaries",
    "ready": True,
    "sections": [
        {
            "h": "字典是什么：键值对",
            "p": "字典用花括号 { } 定义，里面是一对对的 键: 值，条目之间用逗号隔开，"
                 "写成 {键1: 值1, 键2: 值2}。它存的是一种“映射”：给一个键，就能找到对应的值。"
                 "键必须是不可变的类型（字符串、数字、元组等）且不能重复；值可以是任意类型、可以重复。"
                 "注意：PPT 上说字典“无序”，那是旧版本的说法；Python 3.7 起字典会记住插入顺序，"
                 "但访问条目仍然只能靠键，不能靠下标。",
            "code": "d = {\"中国\": 960.1, \"俄罗斯\": 1707.5, \"加拿大\": 997.1}\n"
                    "print(d)\n"
                    "print(type(d))\n"
                    "print(len(d))",
        },
        {
            "h": "创建字典：直接写，或者用 dict()",
            "p": "可以直接用 { } 写出来，也可以写 d = {} 创建空字典。dict() 还能把"
                 "“每个元素都是二元组”的序列变成字典，例如 dict([(\"name\", \"Tom\"), (\"age\", 18)])；"
                 "也可以直接传关键字参数 dict(name=\"Tom\", age=18)。三种写法得到的字典是一样的。",
            "code": "a = {\"name\": \"Tom\", \"age\": 18}\n"
                    "b = dict(name=\"Tom\", age=18)\n"
                    "c = dict([(\"name\", \"Tom\"), (\"age\", 18)])\n"
                    "print(a == b == c)\n"
                    "print(a)\n"
                    "print(len(a))",
        },
        {
            "h": "访问和修改：d[键]",
            "p": "d[键] 取出对应的值；键不存在会抛出 KeyError。赋值语句 d[键] = 值 有两种效果："
                 "键不存在时是新增条目，键已存在时是修改条目的值。可以用 in / not in 判断"
                 "某个键在不在字典里（判断的是键，不是值）。",
            "code": "d = {\"中国\": 960.1, \"加拿大\": 997.1}\n"
                    "print(d[\"中国\"])\n"
                    "d[\"加拿大\"] = 998.5\n"
                    "d[\"美国\"] = 937.3\n"
                    "print(d)\n"
                    "print(\"美国\" in d, \"日本\" in d)",
        },
        {
            "h": "删除：del、pop、popitem、clear",
            "p": "del d[键] 删除指定条目，键不存在会报 KeyError。pop(键, 默认值) 删除并返回该值；"
                 "键不存在时返回给定的默认值，不给默认值就会报错。popitem() 删除并返回最后一个条目（元组）。"
                 "clear() 清空所有条目，字典本身还在（变成 {}）；del d 则是把字典这个对象直接删掉，之后 d 不能再用了。",
            "code": "d = {\"a\": 1, \"b\": 2, \"c\": 3}\n"
                    "del d[\"a\"]\n"
                    "print(d)\n"
                    "print(d.pop(\"b\"))\n"
                    "print(d.pop(\"x\", 0))\n"
                    "print(d.popitem())\n"
                    "print(d)\n"
                    "d.clear()\n"
                    "print(d)",
        },
        {
            "h": "遍历：items、keys、values",
            "p": "d.items() 取出所有“键-值”对（每个是一对二元组），d.keys() 取出所有键，"
                 "d.values() 取出所有值。for k, v in d.items(): 能同时拿到键和值，最常用；"
                 "for k in d.keys(): 拿到键，再用 d[k] 取值。只遍历值用 d.values()，"
                 "但从值反查不到键。",
            "code": "d = {\"俄罗斯\": 1707.5, \"加拿大\": 997.1, \"中国\": 960.1}\n"
                    "for k, v in d.items():\n"
                    "    print(k, v)\n"
                    "print(list(d.keys()))\n"
                    "print(list(d.values()))",
        },
        {
            "h": "get()：取不到时给默认值",
            "p": "d.get(键) 键存在时返回对应的值，不存在时返回 None；d.get(键, 默认值) 在键不存在时"
                 "返回你给的默认值。它和 d[键] 的区别是：d[键] 取不到会报 KeyError，get 不会。"
                 "计数时常用 counts.get(c, 0) + 1 这种写法。",
            "code": "d = {\"苹果\": 3, \"香蕉\": 5}\n"
                    "print(d.get(\"苹果\"))\n"
                    "print(d.get(\"西瓜\"))\n"
                    "print(d.get(\"西瓜\", 0))\n"
                    "print(d.get(\"西瓜\", 0) + 1)",
        },
        {
            "h": "排序：用 sorted 排出想要的顺序",
            "p": "字典本身没有排序方法，但可以用内置的 sorted() 得到排好序的列表。sorted(d) 排的是键，"
                 "得到键的列表；sorted(d.items()) 得到按 (键, 值) 排好的二元组列表；"
                 "sorted(d.items(), key=lambda kv: kv[1]) 按值排。sorted() 不改变原字典。"
                 "（中文按编码排序，结果和拼音顺序不一样，这里尽量用数字或英文。）",
            "code": "d = {\"俄罗斯\": 1707.5, \"加拿大\": 997.1, \"中国\": 960.1}\n"
                    "print(sorted(d))\n"
                    "print(sorted(d.items(), key=lambda kv: kv[1]))\n"
                    "for k, v in sorted(d.items(), key=lambda kv: kv[1], reverse=True):\n"
                    "    print(k, v)",
        },
        {
            "h": "合并：update 和 dict",
            "p": "d.update(另一个字典) 把另一个字典的条目加进 d：d 被修改，另一个字典不变，"
                 "同名键只保留一个（后加的覆盖先前的）。dict(字典1, **字典2) 不修改原来的两个字典，"
                 "而是合并出一个新字典，同名键同样只保留一个。",
            "code": "a = {\"中国\": 960.1, \"美国\": 937.3}\n"
                    "b = {\"加拿大\": 997.1, \"美国\": 938.8}\n"
                    "a.update(b)\n"
                    "print(a)\n"
                    "print(b)\n"
                    "c = dict(a, **{\"日本\": 377.9})\n"
                    "print(c)",
        },
        {
            "h": "字典推导式与计数套路",
            "p": "字典推导式 {表达式: 表达式 for 变量 in 序列} 可以一行造出字典，"
                 "例如 {x: x ** 2 for x in range(1, 5)}。统计出现次数时，先用空字典，"
                 "再用 字典[键] = 字典.get(键, 0) + 1，这是最常见的字典用法。",
            "code": "squares = {x: x ** 2 for x in range(1, 5)}\n"
                    "print(squares)\n"
                    "words = [\"apple\", \"banana\", \"apple\", \"cherry\", \"banana\", \"apple\"]\n"
                    "counts = {}\n"
                    "for w in words:\n"
                    "    counts[w] = counts.get(w, 0) + 1\n"
                    "print(counts)",
        },
        {
            "h": "常见错误与注意点",
            "p": "① 用不存在的键直接取 d[键]，会报 KeyError，想安全取值用 get()。"
                 "② 列表、字典、集合是可变的，不能当键，会报 TypeError；要用多个值当键时请用元组。"
                 "③ 键不能重复，定义时写了两个相同的键，后一个会覆盖前一个。"
                 "④ popitem() 在旧版本里是“随机”删，Python 3.7 之后删的是最后一个条目。"
                 "⑤ d.clear() 只是清空条目，del d 才是把整个字典删掉。",
        },
    ],
    "examples": [
        {
            "title": "统计一句话里每个字符出现的次数",
            "code": "sentence = \"Life is short, we need Python.\"\n"
                    "sentence = sentence.lower()\n"
                    "counts = {}\n"
                    "for c in sentence:\n"
                    "    counts[c] = counts.get(c, 0) + 1\n"
                    "for c, n in sorted(counts.items()):\n"
                    "    print(repr(c), n)",
            "note": "PPT 例 1：先把句子转成小写，再逐个字符计数；用 counts.get(c, 0) + 1 一句就同时处理了"
                    "“第一次出现”和“再次出现”两种情况。",
        },
        {
            "title": "遍历字典：同时取键和值",
            "code": "capitals = {\"中国\": \"北京\", \"日本\": \"东京\", \"法国\": \"巴黎\"}\n"
                    "for country, capital in capitals.items():\n"
                    "    print(\"{}的首都是{}\".format(country, capital))\n"
                    "print(list(capitals.keys()))\n"
                    "print(list(capitals.values()))",
            "note": "for k, v in d.items() 是最推荐的遍历方式；keys() 和 values() 只给你一半的信息。",
        },
        {
            "title": "按面积从大到小输出国家",
            "code": "dicAreas = {\"俄罗斯\": 1707.5, \"加拿大\": 997.1, \"中国\": 960.1}\n"
                    "for k, v in sorted(dicAreas.items(), key=lambda kv: kv[1], reverse=True):\n"
                    "    print(\"{}的面积是{}万平方公里。\".format(k, v))",
            "note": "PPT 例 2：字典本身不能排序，用 sorted() 得到排好的列表；按值排要写 key=lambda kv: kv[1]。",
        },
        {
            "title": "同一批国家的面积和首都合并成一个字典",
            "code": "dicAreas = {\"俄罗斯\": 1707.5, \"加拿大\": 997.1, \"中国\": 960.1, \"美国\": 937.3, \"巴西\": 851.5}\n"
                    "dicCapitals = {\"俄罗斯\": \"莫斯科\", \"加拿大\": \"渥太华\", \"中国\": \"北京\", \"美国\": \"华盛顿\", \"巴西\": \"巴西利亚\"}\n"
                    "dicCountries = {}\n"
                    "for k in dicAreas:\n"
                    "    dicCountries[k] = (dicAreas[k], dicCapitals[k])\n"
                    "print(dicCountries)",
            "note": "PPT 例 5-4：这不是扩充条目，而是把两个字典里同一个键的值合成一个二元组，"
                    "得到“1 个键 → 面积和首都两个值”的新字典。",
        },
        {
            "title": "统计英文句子里的词频",
            "code": "text = \"the quick brown fox jumps over the lazy dog the fox\"\n"
                    "words = text.lower().split()\n"
                    "counts = {}\n"
                    "for w in words:\n"
                    "    counts[w] = counts.get(w, 0) + 1\n"
                    "print(counts)\n"
                    "top = max(counts.values())\n"
                    "print(\"最多:\", [w for w, n in counts.items() if n == top], top)\n"
                    "print(\"只出现一次:\", [w for w, n in counts.items() if n == 1])\n"
                    "print(sorted(counts.items(), key=lambda kv: -kv[1])[:3])",
            "note": "PPT 作业 3：split() 按空格切词，lower() 统一小写；找最高频和只出现一次的词，"
                    "都可以用字典遍历加列表生成式完成。",
        },
        {
            "title": "查联系人：get 给默认提示，赋值修改手机号",
            "code": "dicTXL = {\"小王\": \"13900000001\", \"小李\": \"13900000002\", \"小张\": \"13900000003\"}\n"
                    "dicTXL[\"小王\"] = \"13914000004\"\n"
                    "name = \"小赵\"\n"
                    "print(dicTXL.get(name, \"没有该同学的联系方式\"))\n"
                    "print(dicTXL)",
            "note": "PPT 作业 1：查名字用 get()，查不到就返回提示语；改手机号就是 d[键] = 新值。",
        },
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch7-q01", "type": "choice", "tags": ["字典", "键值"],
     "q": "字典里的一个条目（item）是由什么组成的？",
     "options": ["键和值成对出现，写成 键: 值", "只有一个值", "下标和值", "键和下标"], "answer": 0,
     "explain": "字典里的每个条目都是 键: 值 这样的一对，键和值之间用冒号，条目之间用逗号。"},
    {"id": "ch7-q02", "type": "choice", "tags": ["字典", "键"],
     "q": "下面哪种类型可以当作字典的键？",
     "options": ["列表（list）", "字典（dict）", "字符串（str）", "集合（set）"], "answer": 2,
     "explain": "键必须是不可变类型。字符串、数字、元组可以做键；列表、字典、集合是可变的，不能做键。"},
    {"id": "ch7-q03", "type": "choice", "tags": ["字典", "键"],
     "q": "关于字典的键，下面说法正确的是？",
     "options": ["键可以重复，两个条目都会保留", "键不能重复，同一个键只保留一个条目；定义时写了重复的键，后写的值会覆盖先写的",
                 "只有字符串键可以不唯一", "键重复时程序会直接报错"], "answer": 1,
     "explain": "字典的键是唯一的。写 {\"a\": 1, \"a\": 2} 不会报错，结果是 {\"a\": 2}。"},
    {"id": "ch7-q04", "type": "choice", "tags": ["字典", "添加"],
     "q": "d = {\"a\": 1}，执行 d[\"b\"] = 2 之后，d 是什么？",
     "options": ["报 KeyError", "{'a': 1, 'b': 2}", "{'b': 2}", "仍然是 {'a': 1}"], "answer": 1,
     "explain": "键不存在时，d[键] = 值 是新增条目；键已存在时才是修改。"},
    {"id": "ch7-q05", "type": "choice", "tags": ["字典", "KeyError"],
     "q": "d = {\"a\": 1}，执行 print(d[\"x\"]) 会怎样？",
     "options": ["输出 None", "输出 0", "抛出 KeyError 异常", "自动创建 d[\"x\"] 并输出"], "answer": 2,
     "explain": "用方括号取不存在的键会报 KeyError；想安全取值要用 d.get(\"x\")。"},
    {"id": "ch7-q06", "type": "choice", "tags": ["字典", "get"],
     "q": "d = {\"a\": 1}，d.get(\"x\") 的结果是？",
     "options": ["抛出 KeyError", "None", "0", "空字符串"], "answer": 1,
     "explain": "get(键) 在键不存在时返回 None；d.get(\"x\", 0) 才会返回 0。"},
    {"id": "ch7-q07", "type": "choice", "tags": ["字典", "pop"],
     "q": "d = {\"a\": 1}，d.pop(\"x\", 0) 的结果是？",
     "options": ["抛出 KeyError", "返回默认值 0", "返回 None", "删掉整个字典"], "answer": 1,
     "explain": "pop(键, 默认值)：键在就删除并返回它的值；键不在就返回给定的默认值，不报错。"},
    {"id": "ch7-q08", "type": "choice", "tags": ["字典", "遍历"],
     "q": "想同时拿到字典的键和值来遍历，推荐哪种写法？",
     "options": ["for k in d:", "for k, v in d.items():", "for v in d.values():", "for i in range(len(d)):"],
     "answer": 1,
     "explain": "d.items() 返回所有 键-值 对，for k, v in d.items() 能同时取到键和值；"
                "values() 只有值，拿不到对应的键。"},
    {"id": "ch7-q09", "type": "choice", "tags": ["字典", "合并"],
     "q": "d.update(另一个字典) 的作用是？",
     "options": ["返回一个新的字典，d 不变", "把另一个字典的条目加进 d，同名键被覆盖，d 被修改",
                 "删掉 d 中与另一个字典相同的键", "清空 d"], "answer": 1,
     "explain": "update 在原有字典上扩充：d 变了，参数里的字典不变；同名键只保留一个（后加的覆盖先前的）。"},
    {"id": "ch7-q10", "type": "choice", "tags": ["字典", "排序"],
     "q": "d = {\"b\": 2, \"a\": 1}，sorted(d) 返回什么？",
     "options": ["按值排序的列表 [1, 2]", "按键排序的列表 ['a', 'b']", "排好序的字典 {'a': 1, 'b': 2}",
                 "会报错，因为字典不能排序"], "answer": 1,
     "explain": "sorted(字典) 遍历的是它的键，返回键排序后的列表；不会改原字典。sorted(d.items()) 才拿到成对的条目。"},
    {"id": "ch7-q11", "type": "choice", "tags": ["字典", "删除"],
     "q": "d.clear() 和 del d 的区别是？",
     "options": ["完全一样", "clear() 把条目清空，字典还在（变成 {}）；del d 把字典对象删掉，之后不能再访问 d",
                 "clear() 会删掉整个字典", "del d 只清空条目"], "answer": 1,
     "explain": "clear() 是清空内容，d 仍然存在；del d 是删除变量名 d，之后再访问 d 会报 NameError。"},
    {"id": "ch7-q12", "type": "choice", "tags": ["字典", "popitem"],
     "q": "d = {\"a\": 1, \"b\": 2}，在 Python 3.7 及以后，d.popitem() 删除并返回的是？",
     "options": ["第一个条目 ('a', 1)", "最后一个条目 ('b', 2)", "随机一个条目", "None"], "answer": 1,
     "explain": "popitem() 以元组形式返回被删除的条目。旧版本说它“随机”，Python 3.7 起字典有序，"
                "popitem() 删的是最后一个条目。"},
    # ---------------- 读代码写输出 ----------------
    {"id": "ch7-o01", "type": "output", "tags": ["字典", "取值"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1, \"b\": 2}\nprint(d[\"a\"] + d[\"b\"])",
     "answer": "3",
     "explain": "d[\"a\"] 是 1，d[\"b\"] 是 2，相加得 3。"},
    {"id": "ch7-o02", "type": "output", "tags": ["字典", "修改"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1}\nd[\"b\"] = 2\nd[\"a\"] = 10\nprint(d)",
     "answer": "{'a': 10, 'b': 2}",
     "explain": "键不存在是新增（b），键已存在是修改（a 改成 10）。"},
    {"id": "ch7-o03", "type": "output", "tags": ["字典", "get"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1}\nprint(d.get(\"x\", 0))",
     "answer": "0",
     "explain": "键 x 不存在，get 返回给定的默认值 0。"},
    {"id": "ch7-o04", "type": "output", "tags": ["字典", "keys"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1, \"b\": 2}\nprint(list(d.keys()))\nprint(list(d.values()))",
     "answer": "['a', 'b']\n[1, 2]",
     "explain": "keys() 给出所有键、values() 给出所有值，转成列表后按插入顺序打印。"},
    {"id": "ch7-o05", "type": "output", "tags": ["字典", "len"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1, \"b\": 2}\nprint(len(d))\nd.pop(\"a\")\nprint(d)",
     "answer": "2\n{'b': 2}",
     "explain": "len(d) 是条目数 2；pop(\"a\") 删掉 a 这一条，剩下 {'b': 2}。"},
    {"id": "ch7-o06", "type": "output", "tags": ["字典", "遍历"],
     "q": "下面这段代码输出什么？",
     "code": "for k, v in {\"x\": 1, \"y\": 2}.items():\n    print(k, v)",
     "answer": "x 1\ny 2",
     "explain": "items() 一次给出键和值，按插入顺序遍历。"},
    {"id": "ch7-o07", "type": "output", "tags": ["字典", "排序"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"b\": 2, \"a\": 3, \"c\": 1}\nprint(sorted(d.items(), key=lambda kv: kv[1]))",
     "answer": "[('c', 1), ('b', 2), ('a', 3)]",
     "explain": "按每个二元组的第 2 个元素（即值）从小到大排，得到三对 (键, 值)。"},
    {"id": "ch7-o08", "type": "output", "tags": ["字典", "合并"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1, \"b\": 2}\ne = dict(d, c=3)\nprint(e)",
     "answer": "{'a': 1, 'b': 2, 'c': 3}",
     "explain": "dict(d, c=3) 用 d 的所有条目再加上 c=3，生成一个新字典，d 本身不变。"},
    {"id": "ch7-o09", "type": "output", "tags": ["字典", "in"],
     "q": "下面这段代码输出什么？",
     "code": "d = {\"a\": 1}\nprint(\"a\" in d, \"x\" in d)",
     "answer": "True False",
     "explain": "in 判断的是键在不在字典里，a 在、x 不在。"},
    # ---------------- 填空题 ----------------
    {"id": "ch7-f01", "type": "fill", "tags": ["字典", "get", "计数"],
     "q": "把 ___ 补完整，统计字符串里每个字符出现的次数。",
     "code": "sentence = \"banana\"\ncounts = {}\nfor c in sentence:\n    counts[c] = ___ + 1\nprint(counts)",
     "answer": "counts.get(c, 0)",
     "out": "{'b': 1, 'a': 3, 'n': 2}",
     "explain": "counts.get(c, 0) 在键不存在时返回 0，存在时返回当前计数，再加 1 就完成了计数。"},
    {"id": "ch7-f02", "type": "fill", "tags": ["字典", "添加"],
     "q": "把 ___ 补完整，让字典多出一个键 \"b\"，值为 2。",
     "code": "d = {\"a\": 1}\nd[\"___\"] = 2\nprint(d)",
     "answer": "b",
     "out": "{'a': 1, 'b': 2}",
     "explain": "用方括号赋值，键 b 原本不存在，所以是新增条目。"},
    {"id": "ch7-f03", "type": "fill", "tags": ["字典", "遍历", "items"],
     "q": "把 ___ 补完整，让循环能同时拿到键 k 和值 v。",
     "code": "d = {\"a\": 1, \"b\": 2}\nfor k, v in d.___():\n    print(k, v)\nprint(\"done\")",
     "answer": "items",
     "out": "a 1\nb 2\ndone",
     "explain": "d.items() 返回所有 键-值 对，for k, v in d.items() 可以同时解包出键和值。"},
    {"id": "ch7-f04", "type": "fill", "tags": ["字典", "pop", "默认值"],
     "q": "把 ___ 补完整，键 \"x\" 不存在时让 pop 返回默认值 0。",
     "code": "d = {\"a\": 1}\nprint(d.pop(\"x\", ___))\nprint(d)",
     "answer": "0",
     "out": "0\n{'a': 1}",
     "explain": "pop(键, 默认值)：键不存在时就返回这个默认值，字典不变。如果不给默认值，这里会报 KeyError。"},
    {"id": "ch7-f05", "type": "fill", "tags": ["字典", "合并", "update"],
     "q": "把 ___ 补完整，把字典 b 的条目加进字典 a。",
     "code": "a = {\"a\": 1}\nb = {\"b\": 2}\na.___(b)\nprint(a)",
     "answer": "update",
     "out": "{'a': 1, 'b': 2}",
     "explain": "a.update(b) 把 b 的条目加进 a，a 被修改，b 不变。"},
    {"id": "ch7-f06", "type": "fill", "tags": ["字典", "keys", "排序"],
     "q": "把 ___ 补完整，输出按从小到大排好的键列表。",
     "code": "d = {\"b\": 2, \"a\": 1}\nprint(sorted(d.___()))",
     "answer": "keys",
     "out": "['a', 'b']",
     "explain": "d.keys() 给出所有键，sorted() 把它们排序成列表；直接 sorted(d) 效果一样。"},
]
