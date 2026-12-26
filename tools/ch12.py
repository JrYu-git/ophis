# -*- coding: utf-8 -*-
"""第 12 章：NumPy 科学计算（内容来自老师 PPT Chapter 12；Matplotlib 细节留给第 13 章）。"""

CHAPTER = {
    "id": 12,
    "title": "NumPy 科学计算",
    "title_en": "NumPy",
    "ready": True,
    "sections": [
        {
            "h": "为什么要用数组：ndarray",
            "p": "列表的 + 是拼接、* 是重复，不会对元素逐个做运算。NumPy 的 ndarray（N 维数组）"
                 "把一组数当成一个整体，可以直接写 a ** 2 + b ** 3，对每个元素分别计算。"
                 "科学计算里，NumPy 负责组织数据，Matplotlib 负责展示数据（画图在第 13 章）。",
            "code": "import numpy as np\n"
                    "a = np.array([1, 2, 3, 4])\n"
                    "b = np.array([5, 6, 7, 8])\n"
                    "print(a ** 2 + b ** 3)\n"
                    "print(a + b)",
        },
        {
            "h": "创建数组与基本属性",
            "p": "np.array(列表) 创建数组。ndim 是维数（秩），shape 是各维长度组成的元组，"
                 "size 是元素总数，dtype 是元素类型，itemsize 是每个元素占的字节数。"
                 "数组里的元素必须是同一类型（同质）。"
                 "这里写 dtype=np.int32 是为了和 PPT 的输出一致；不写 dtype 时，"
                 "整数数组的默认类型随平台不同（常见是 int64）。",
            "code": "import numpy as np\n"
                    "b = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)\n"
                    "print(b.ndim, b.shape, b.size)\n"
                    "print(b.dtype, b.itemsize)",
        },
        {
            "h": "常用创建函数：arange / zeros / ones / linspace / eye",
            "p": "arange(起始, 结束, 步长) 和 range 一样左闭右开，不含结束值；"
                 "zeros / ones 按给定的形状生成全 0 / 全 1 的浮点数组；"
                 "linspace(起始, 结束, 个数) 默认包含两端，个数由第三个参数决定；"
                 "eye(n) 生成 n 阶单位矩阵。",
            "code": "import numpy as np\n"
                    "print(np.arange(6))\n"
                    "print(np.zeros((2, 2)))\n"
                    "print(np.ones((2, 3)))\n"
                    "print(np.eye(2))\n"
                    "print(np.linspace(0, 1, 5))\n"
                    "print(np.arange(1, 5, 0.5))",
        },
        {
            "h": "数组运算与广播",
            "p": "数组之间的 + - * / 都是逐元素运算（不是矩阵乘法），a / b 得到浮点数组。"
                 "数组和单个数字运算时，数字作用到每个元素上。"
                 "形状不同的数组也能运算，NumPy 会按广播规则自动对齐："
                 "比如 (2,1) + (2,) 会广播成 (2,2)。",
            "code": "import numpy as np\n"
                    "a = np.array([1, 2, 3])\n"
                    "b = np.array([4, 5, 6])\n"
                    "print(a + b)\n"
                    "print(a - b)\n"
                    "print(a * b)\n"
                    "print(a / b)\n"
                    "print(a + 1)\n"
                    "print(a * 5)\n"
                    "c = np.array([[1], [2]])\n"
                    "d = np.array([10, 20])\n"
                    "print(c + d)",
        },
        {
            "h": "索引与切片",
            "p": "一维数组的索引、切片和列表一样：a[0]、a[-1]、a[1:4]（不含结束）、a[::2]（步长）。"
                 "多维数组用逗号分隔各维：m[0, 1] 取第 0 行第 1 列，m[:, 1] 取所有行的第 1 列，"
                 "m[1, :] 取第 1 行的所有列。注意：数组的切片是视图，改切片会影响原数组。",
            "code": "import numpy as np\n"
                    "a = np.array([10, 20, 30, 40, 50])\n"
                    "print(a[0], a[-1])\n"
                    "print(a[1:4])\n"
                    "print(a[::2])\n"
                    "m = np.arange(6).reshape(2, 3)\n"
                    "print(m[0, 1], m[-1, -1])\n"
                    "print(m[:, 1])\n"
                    "print(m[1, :])",
        },
        {
            "h": "布尔索引：按条件筛选",
            "p": "把条件（如 a > 60）作用到数组上，会得到同形状的布尔数组；"
                 "再用这个布尔数组当下标 a[a > 60]，就能把满足条件的元素选出来。"
                 "多个条件用 &（与）、|（或）组合，每个条件要加括号；"
                 "布尔数组还能配合 sum() 统计满足条件的个数。",
            "code": "import numpy as np\n"
                    "scores = np.array([90, 55, 78, 45, 88])\n"
                    "print(scores > 60)\n"
                    "print(scores[scores > 60])\n"
                    "print(scores[(scores > 60) & (scores < 90)])\n"
                    "print((scores > 60).sum())",
        },
        {
            "h": "聚合函数：sum / mean / max / min",
            "p": "a.sum()、a.mean()、a.max()、a.min() 是数组的方法，也可以写 np.sum(a)、np.mean(a)。"
                 "mean 的结果是浮点数。对二维数组，axis=0 沿列方向求（每一列一个结果），"
                 "axis=1 沿行方向求（每一行一个结果）；不写 axis 时对整个数组求。"
                 "argmax() 返回最大值所在的位置（把数组拉平后从 0 数）。",
            "code": "import numpy as np\n"
                    "m = np.array([[1, 2, 3], [4, 5, 6]])\n"
                    "print(m.sum(), m.mean(), m.max(), m.min())\n"
                    "print(m.sum(axis=0))\n"
                    "print(m.max(axis=1))\n"
                    "print(m.argmax())",
        },
        {
            "h": "形状变换：reshape 与转置",
            "p": "reshape(行, 列) 在不改变元素个数的前提下换形状，常和 arange 连用生成矩阵；"
                 "某一维写 -1 表示由 NumPy 自动算出来。a.T 或 np.transpose(a) 是转置（行列互换）。"
                 "reshape 通常返回共享数据的视图，并没有复制元素。",
            "code": "import numpy as np\n"
                    "a = np.arange(6)\n"
                    "print(a.reshape(2, 3))\n"
                    "print(a.reshape(2, 3).T)\n"
                    "print(a.reshape(2, 3).T.shape)\n"
                    "print(a.reshape(3, -1))",
        },
        {
            "h": "矩阵运算与 linalg",
            "p": "A.dot(B) 或 A @ B 是矩阵乘法（要满足 A 的列数等于 B 的行数），"
                 "注意它和 A * B（逐元素相乘）不同。np.linalg.det 求行列式，"
                 "np.linalg.inv 求逆矩阵；A.dot(np.linalg.inv(A)) 应该得到单位矩阵。",
            "code": "import numpy as np\n"
                    "A = np.arange(6).reshape(2, 3)\n"
                    "B = np.arange(6).reshape(3, 2)\n"
                    "print(A.dot(B))\n"
                    "print(A @ B)\n"
                    "C = np.arange(4).reshape(2, 2)\n"
                    "print(C)\n"
                    "print(np.linalg.det(C))\n"
                    "print(np.linalg.inv(C))\n"
                    "print(C.dot(np.linalg.inv(C)))",
        },
        {
            "h": "数组的文件读写（了解）",
            "p": "np.savetxt(文件名, 数组, fmt='%d', delimiter=',') 把数组存成文本，"
                 "delimiter=',' 得到 CSV 格式；np.loadtxt(文件名, delimiter=',') 再把它读回来。"
                 "下面用临时目录演示，不会在项目里留下文件。",
            "code": "import os\n"
                    "import tempfile\n"
                    "import numpy as np\n"
                    "data = np.arange(6).reshape(2, 3)\n"
                    "path = os.path.join(tempfile.gettempdir(), \"ch12_demo.csv\")\n"
                    "np.savetxt(path, data, fmt=\"%d\", delimiter=\",\")\n"
                    "print(np.loadtxt(path, delimiter=\",\", dtype=int))\n"
                    "os.remove(path)",
        },
    ],
    "examples": [
        {"title": "PPT 例题：C = A² + B³",
         "code": "import numpy as np\n"
                 "A = np.array([1, 2, 3, 4])\n"
                 "B = np.array([5, 6, 7, 8])\n"
                 "C = A ** 2 + B ** 3\n"
                 "print(C)",
         "note": "如果 A、B 是 Python 列表，** 和 + 都不会逐元素计算；转成 ndarray 后，一组数可以像单个变量一样算。"},
        {"title": "三维数组 room 的索引（PPT 例题）",
         "code": "import numpy as np\n"
                 "room = np.array([[[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]],\n"
                 "                 [[12, 13, 14, 15], [16, 17, 18, 19], [20, 21, 22, 23]]])\n"
                 "print(room[0, 0, 0])\n"
                 "print(room[:, 0, 0])\n"
                 "print(room[0, :, :])",
         "note": "room 是 2×3×4 的三维数组（2 层、每层 3 行、每行 4 列）。room[0, 0, 0] 取第 0 层第 0 行第 0 列，等价于 room[0][0][0]。"},
        {"title": "布尔索引筛选成绩",
         "code": "import numpy as np\n"
                 "scores = np.array([90, 55, 78, 45, 88])\n"
                 "print(scores >= 60)\n"
                 "print(scores[scores >= 60])\n"
                 "print((scores >= 60).sum())",
         "note": "scores >= 60 得到布尔数组；把它当下标就能选出及格的分数，.sum() 数出及格人数。"},
        {"title": "广播：给每一列加不同的分",
         "code": "import numpy as np\n"
                 "scores = np.array([[90, 80, 70], [60, 80, 85]])\n"
                 "bonus = np.array([5, 0, 10])\n"
                 "print(scores + bonus)\n"
                 "print(scores.mean(axis=1))",
         "note": "scores 是 (2,3)，bonus 是 (3,)，广播成 (2,3) 后按列相加；axis=1 是按行求平均。"},
        {"title": "reshape 与转置",
         "code": "import numpy as np\n"
                 "a = np.arange(6)\n"
                 "m = a.reshape(2, 3)\n"
                 "print(m)\n"
                 "print(m.T)\n"
                 "print(m.T.shape)",
         "note": "reshape 不改变元素，只换形状；T 是转置，形状从 (2,3) 变成 (3,2)。"},
        {"title": "矩阵乘法、行列式与逆矩阵（PPT 例题）",
         "code": "import numpy as np\n"
                 "A = np.arange(6).reshape(2, 3)\n"
                 "B = np.arange(6).reshape(3, 2)\n"
                 "print(A.dot(B))\n"
                 "C = np.arange(4).reshape(2, 2)\n"
                 "print(np.linalg.det(C))\n"
                 "print(np.linalg.inv(C))\n"
                 "print(C.dot(np.linalg.inv(C)))",
         "note": "A.dot(B)（或 A @ B）是矩阵内积；C 的行列式是 -2.0，C 与它的逆矩阵相乘得到单位矩阵。"},
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch12-q01", "type": "choice", "tags": ["NumPy", "导入"],
     "q": "用 import numpy as np 导入后，下面哪种写法能创建数组？",
     "options": ["np.array([1, 2, 3])", "array([1, 2, 3])", "np.arr([1, 2, 3])", "np.list([1, 2, 3])"],
     "answer": 0,
     "explain": "np.array 是创建数组的函数；只写 array 会报 NameError（除非之前单独导入过 array）。"},
    {"id": "ch12-q02", "type": "choice", "tags": ["ndarray", "dtype"],
     "q": "ndarray 对元素的要求是？",
     "options": ["所有元素必须是同一类型", "元素类型可以任意混用", "只能是整数", "只能是浮点数"],
     "answer": 0,
     "explain": "ndarray 由同质元素组成，dtype 描述所有元素统一的类型。"},
    {"id": "ch12-q03", "type": "choice", "tags": ["ndarray", "shape"],
     "q": "b = np.array([[1, 2, 3], [4, 5, 6]])，b.shape 是？",
     "options": ["(2, 3)", "(3, 2)", "6", "2"], "answer": 0,
     "explain": "数组是 2 行 3 列，shape 是 (2, 3)；6 是 size。"},
    {"id": "ch12-q04", "type": "choice", "tags": ["ndarray", "维度"],
     "q": "同一数组 b = np.array([[1, 2, 3], [4, 5, 6]])，b.ndim 是？",
     "options": ["2", "3", "6", "(2, 3)"], "answer": 0,
     "explain": "ndim 是维数（秩），二维数组的 ndim 是 2。"},
    {"id": "ch12-q05", "type": "choice", "tags": ["创建数组", "dtype"],
     "q": "np.zeros((2, 3)) 生成的数组默认是什么类型？",
     "options": ["int64", "float64", "bool", "str"], "answer": 1,
     "explain": "zeros / ones 默认是 float64，所以打印出来带小数点；需要整数要写 dtype=int。"},
    {"id": "ch12-q06", "type": "choice", "tags": ["arange", "创建数组"],
     "q": "np.arange(1, 5) 的结果是？",
     "options": ["array([1, 2, 3, 4])", "array([1, 2, 3, 4, 5])", "array([1, 2, 3])", "array([5, 4, 3, 2, 1])"],
     "answer": 0,
     "explain": "arange 左闭右开，和 range 一样不包含结束值 5。"},
    {"id": "ch12-q07", "type": "choice", "tags": ["linspace", "创建数组"],
     "q": "np.linspace(0, 1, 5) 有几个元素？",
     "options": ["5", "4", "6", "0"], "answer": 0,
     "explain": "第三个参数就是元素个数；默认 endpoint=True，包含 0 和 1。"},
    {"id": "ch12-q08", "type": "choice", "tags": ["数组运算", "逐元素"],
     "q": "a = np.array([1, 2, 3])，b = np.array([4, 5, 6])，a + b 的结果是？",
     "options": ["array([5, 7, 9])", "array([1, 2, 3, 4, 5, 6])", "array([4, 10, 18])", "array([5, 5, 5])"],
     "answer": 0,
     "explain": "数组的 + 是逐元素相加，不是列表那样的拼接。"},
    {"id": "ch12-q09", "type": "choice", "tags": ["广播", "数组运算"],
     "q": "np.array([[1], [2]]) + np.array([10, 20]) 的结果形状和值是？",
     "options": ["形状 (2, 2)：[[11, 21], [12, 22]]", "报错，形状不同不能相加",
                 "形状 (2,)：[11, 22]", "形状 (4,)：[11, 21, 12, 22]"],
     "answer": 0,
     "explain": "(2,1) 与 (2,) 广播成 (2,2)，每一行都加上 [10, 20]。"},
    {"id": "ch12-q10", "type": "choice", "tags": ["切片", "视图"],
     "q": "a = np.arange(5)，s = a[1:4]，执行 s[0] = 99 之后 a 变成？",
     "options": ["array([ 0, 99, 2, 3, 4])", "array([0, 1, 2, 3, 4])",
                 "array([99, 0, 2, 3, 4])", "array([0, 99, 2, 3])"],
     "answer": 0,
     "explain": "数组的切片是视图，和原数组共享数据，改 s 会改到 a。"},
    {"id": "ch12-q11", "type": "choice", "tags": ["聚合", "axis"],
     "q": "m = np.arange(6).reshape(2, 3)，m.sum(axis=0) 的结果是？",
     "options": ["array([3, 5, 7])", "array([3, 12])", "15", "array([[0, 1, 2], [3, 4, 5]])"],
     "answer": 0,
     "explain": "axis=0 沿行方向压缩，得到每一列的和：0+3、1+4、2+5。"},
    {"id": "ch12-q12", "type": "choice", "tags": ["转置", "reshape"],
     "q": "m = np.arange(6).reshape(2, 3)，m.T.shape 是？",
     "options": ["(3, 2)", "(2, 3)", "(6,)", "2"], "answer": 0,
     "explain": "T 是转置，行列互换，形状从 (2, 3) 变成 (3, 2)。"},
    # ---------------- 选择题（追加） ----------------
    {"id": "ch12-q13", "type": "choice", "tags": ["矩阵", "乘法"],
     "q": "A = np.arange(6).reshape(2, 3)，B = np.arange(6).reshape(3, 2)，A @ B 的形状是？",
     "options": ["(2, 2)", "(3, 3)", "(2, 3)", "会报错，因为形状不同"],
     "answer": 0,
     "explain": "矩阵乘法要求左边列数等于右边行数：(2, 3) @ (3, 2) 得到 (2, 2)。"},
    {"id": "ch12-q14", "type": "choice", "tags": ["数组运算", "点积"],
     "q": "a = np.array([1, 2, 3])，b = np.array([4, 5, 6])，a * b 和 np.dot(a, b) 的结果分别是？",
     "options": ["[4, 10, 18] 和 32", "32 和 [4, 10, 18]", "两者都是 [4, 10, 18]", "两者都是 32"],
     "answer": 0,
     "explain": "a * b 是逐元素相乘：[1*4, 2*5, 3*6] = [4, 10, 18]；np.dot 对一维数组做内积：1*4 + 2*5 + 3*6 = 32。"},
    {"id": "ch12-q15", "type": "choice", "tags": ["等距取数", "参数"],
     "q": "np.linspace(1, 5, 4, endpoint=False) 的结果是？",
     "options": ["[1. 2. 3. 4.]", "[1. 2.5 4.]", "[1. 2. 3. 4. 5.]", "[2. 3. 4. 5.]"],
     "answer": 0,
     "explain": "linspace 默认包含结束值；endpoint=False 时不包含 5，在 [1, 5) 上均匀取 4 个点，间隔为 (5-1)/4=1。"},
    {"id": "ch12-q16", "type": "choice", "tags": ["单位矩阵", "创建数组"],
     "q": "np.eye(3) 生成的是什么？",
     "options": ["3 阶单位矩阵：对角线为 1、其余为 0", "3 行 3 列的全 1 数组",
                 "由 3 个 1 组成的一维数组", "对角线为 3 的 3 阶矩阵"],
     "answer": 0,
     "explain": "eye(n) 生成 n 阶单位矩阵，对角线是 1，其余位置是 0，默认类型是浮点。"},
    {"id": "ch12-q17", "type": "choice", "tags": ["布尔索引", "条件"],
     "q": "a = np.array([12, 5, 18, 9, 20])，要选出 5 和 20 之间（不含两端）的元素，下面哪种写法正确？",
     "options": ["a[(a > 5) & (a < 20)]", "a[a > 5 and a < 20]", "a[5 < a < 20]", "a[(a > 5) + (a < 20)]"],
     "answer": 0,
     "explain": "数组的多个条件用 & 或 | 连接，并且每个条件都要加括号；and / or 只能用于单个布尔值，直接写 5 < a < 20 也会报错。"},
    {"id": "ch12-q18", "type": "choice", "tags": ["聚合", "轴向"],
     "q": "m 的形状是 (2, 3)，m.sum(axis=1) 的结果是什么？",
     "options": ["长度为 2 的数组，每个元素是一行的和", "长度为 3 的数组，每个元素是一列的和",
                 "一个数，所有元素的总和", "形状仍为 (2, 3) 的数组"],
     "answer": 0,
     "explain": "axis=1 沿行方向压缩，把每一行的 3 个数加起来，得到长度 2 的结果；axis=0 才是对每一列求和。"},
    {"id": "ch12-q19", "type": "choice", "tags": ["矩阵", "线性代数"],
     "q": "A 是一个方阵，np.linalg.det(A) 和 np.linalg.inv(A) 分别返回什么？",
     "options": ["A 的行列式（一个数）和 A 的逆矩阵", "A 的逆矩阵和 A 的行列式（一个数）",
                 "两个都是矩阵", "两个都是一个数"],
     "answer": 0,
     "explain": "det 计算行列式，结果是一个数；inv 计算逆矩阵，结果是一个矩阵。A.dot(np.linalg.inv(A)) 应该得到单位矩阵。"},
    {"id": "ch12-q20", "type": "choice", "tags": ["文件读写", "保存"],
     "q": "np.savetxt('data.csv', data, fmt='%d', delimiter=',') 把数组保存成了什么？",
     "options": ["用逗号分隔的文本文件（CSV）", "Excel 工作簿", "一张图片",
                 "NumPy 专用的压缩二进制文件"],
     "answer": 0,
     "explain": "savetxt 把数组写成文本，delimiter=',' 指定用逗号分隔，fmt='%d' 指定按整数格式写入；loadtxt 可以再把它读回来。"},

    # ---------------- 读代码写输出 ----------------
    {"id": "ch12-o01", "type": "output", "tags": ["数组运算", "逐元素"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.array([1, 2, 3])\nprint(a * 2)",
     "answer": "[2 4 6]",
     "explain": "数组乘 2 是每个元素都乘 2。打印数组时方括号内用空格分隔，不带逗号。"},
    {"id": "ch12-o02", "type": "output", "tags": ["切片", "步长"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.arange(4)\nprint(a[::-1])",
     "answer": "[3 2 1 0]",
     "explain": "a[::-1] 用步长 -1 把数组倒过来。"},
    {"id": "ch12-o03", "type": "output", "tags": ["切片", "索引"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nm = np.arange(6).reshape(2, 3)\nprint(m[1:, 1:])",
     "answer": "[[4 5]]",
     "explain": "行取第 1 行到最后、列取第 1 列到最后，剩下元素 4、5，组成 1×2 的数组。"},
    {"id": "ch12-o04", "type": "output", "tags": ["布尔索引", "筛选"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.array([5, 8, 3, 9])\nprint(a[a > 5])",
     "answer": "[8 9]",
     "explain": "条件 a > 5 选中 8 和 9。"},
    {"id": "ch12-o05", "type": "output", "tags": ["聚合", "mean"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.array([1, 2, 3, 4])\nprint(a.sum(), a.mean())",
     "answer": "10 2.5",
     "explain": "sum 是 10；mean 是 10/4 = 2.5，结果是浮点数。"},
    {"id": "ch12-o06", "type": "output", "tags": ["聚合", "axis"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nm = np.array([[1, 2], [3, 4]])\nprint(m.max(axis=1))",
     "answer": "[2 4]",
     "explain": "axis=1 是每一行求最大值：max(1, 2)=2，max(3, 4)=4。"},
    {"id": "ch12-o07", "type": "output", "tags": ["转置", "reshape"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.arange(6).reshape(2, 3)\nprint(a.T)",
     "answer": "[[0 3]\n [1 4]\n [2 5]]",
     "explain": "转置后第 i 行是原数组的第 i 列。"},
    {"id": "ch12-o08", "type": "output", "tags": ["linspace", "创建数组"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nprint(np.linspace(0, 1, 3))",
     "answer": "[0.  0.5 1. ]",
     "explain": "linspace(0, 1, 3) 在 0 到 1 之间均匀取 3 个数，默认包含两端。"},
    {"id": "ch12-o09", "type": "output", "tags": ["聚合", "axis"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.arange(6).reshape(2, 3)\nprint(a.sum(axis=0))",
     "answer": "[3 5 7]",
     "explain": "每一列求和：0+3=3，1+4=5，2+5=7。"},
    # ---------------- 读代码写输出（追加） ----------------
    {"id": "ch12-o10", "type": "output", "tags": ["生成数组", "步长"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nprint(np.arange(1, 5, 0.5))",
     "answer": "[1.  1.5 2.  2.5 3.  3.5 4.  4.5]",
     "explain": "arange 的第三个参数是步长，从 1 开始每次加 0.5，不包含结束值 5；步长是小数，所以数组是浮点类型。"},
    {"id": "ch12-o11", "type": "output", "tags": ["单位矩阵", "创建数组"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nprint(np.eye(3))",
     "answer": "[[1. 0. 0.]\n [0. 1. 0.]\n [0. 0. 1.]]",
     "explain": "eye(3) 是 3 阶单位矩阵，默认是浮点数组，打印时带小数点。"},
    {"id": "ch12-o12", "type": "output", "tags": ["广播", "数组运算"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.arange(3).reshape(3, 1)\nb = np.arange(3)\nprint(a + b)",
     "answer": "[[0 1 2]\n [1 2 3]\n [2 3 4]]",
     "explain": "a 的形状是 (3,1)，b 是 (3,)，广播后都变成 (3,3)：每一行加上 b 的 [0, 1, 2]。"},
    {"id": "ch12-o13", "type": "output", "tags": ["矩阵", "乘法"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nA = np.arange(6).reshape(2, 3)\nB = np.arange(6).reshape(3, 2)\nprint(A @ B)",
     "answer": "[[10 13]\n [28 40]]",
     "explain": "A 是 2 行 3 列、B 是 3 行 2 列，@ 是矩阵乘法，结果是 2 行 2 列：第一行 = 0*0+1*2+2*4=10、0*1+1*3+2*5=13，其余类推。"},
    {"id": "ch12-o14", "type": "output", "tags": ["布尔索引", "筛选"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\na = np.array([12, 5, 18, 9, 20])\nprint(a[(a > 5) & (a < 20)])\nprint((a > 10).sum())",
     "answer": "[12 18  9]\n3",
     "explain": "第一个 print 用 & 组合两个条件，选出 12、18、9；布尔数组的 sum() 统计 True 的个数，大于 10 的有 12、18、20 共 3 个。"},
    {"id": "ch12-o15", "type": "output", "tags": ["多维数组", "索引"],
     "q": "下面这段代码输出什么？",
     "code": "import numpy as np\nroom = np.arange(24).reshape(2, 3, 4)\nprint(room.shape)\nprint(room[:, 0, 0])",
     "answer": "(2, 3, 4)\n[ 0 12]",
     "explain": "reshape(2,3,4) 得到 2 层、每层 3 行、每行 4 列的数组；room[:, 0, 0] 取每层第 0 行第 0 列，即 0 和 12。"},

    # ---------------- 填空题 ----------------
    {"id": "ch12-f01", "type": "fill", "tags": ["切片", "步长"],
     "q": "下面的代码想输出 [0 2 4]，把 ___ 换成什么？",
     "code": "import numpy as np\na = np.arange(6)\nprint(a[::___])",
     "answer": "2",
     "out": "[0 2 4]",
     "explain": "步长为 2，从下标 0 开始隔一个取一个。"},
    {"id": "ch12-f02", "type": "fill", "tags": ["ones", "创建数组"],
     "q": "补全代码，使输出是 2 行 3 列的全 1 浮点数组。",
     "code": "import numpy as np\nprint(np.___((2, 3)))",
     "answer": "ones",
     "out": "[[1. 1. 1.]\n [1. 1. 1.]]",
     "explain": "np.ones 生成全 1 的数组，默认类型 float64，所以打印时带小数点。"},
    {"id": "ch12-f03", "type": "fill", "tags": ["reshape", "形状"],
     "q": "补全代码，让 6 个元素变成 2 行 3 列。",
     "code": "import numpy as np\na = np.arange(6)\nprint(a.reshape(___))",
     "answer": ["(2, 3)", "-1, 3"],
     "out": "[[0 1 2]\n [3 4 5]]",
     "explain": "6 个元素排成 2 行 3 列；-1 表示这一维由 NumPy 自动算出来，所以 -1, 3 也可以。"},
    {"id": "ch12-f04", "type": "fill", "tags": ["聚合", "axis"],
     "q": "补全代码，使输出为 [4 6]（每一列的和）。",
     "code": "import numpy as np\nm = np.array([[1, 2], [3, 4]])\nprint(m.___(axis=0))",
     "answer": "sum",
     "out": "[4 6]",
     "explain": "axis=0 按列求和：1+3=4，2+4=6。"},
    # ---------------- 填空题（追加） ----------------
    {"id": "ch12-f05", "type": "fill", "tags": ["生成数组", "步长"],
     "q": "补全代码，使输出为 [0 2 4 6 8]。",
     "code": "import numpy as np\nprint(np.arange(0, 10, ___))",
     "answer": "2",
     "out": "[0 2 4 6 8]",
     "explain": "arange 第三个参数是步长，写 2 就会隔一个取一个，结束值 10 不含在内。"},
    {"id": "ch12-f06", "type": "fill", "tags": ["单位矩阵", "创建数组"],
     "q": "补全代码，使输出为 2 阶单位矩阵。",
     "code": "import numpy as np\nprint(np.___(2))",
     "answer": "eye",
     "out": "[[1. 0.]\n [0. 1.]]",
     "explain": "np.eye(n) 生成 n 阶单位矩阵，对角线为 1、其余为 0，默认是浮点类型。"},
    {"id": "ch12-f07", "type": "fill", "tags": ["广播", "数组运算"],
     "q": "补全 np.array(___)，使每一列分别加上 10、20、30。",
     "code": "import numpy as np\nm = np.arange(6).reshape(2, 3)\nprint(m + np.array(___))",
     "answer": "[10, 20, 30]",
     "out": "[[10 21 32]\n [13 24 35]]",
     "explain": "m 的形状是 (2,3)，一维数组 [10,20,30] 的形状是 (3,)，广播后每一行都加上它，结果仍是 (2,3)。"},
    {"id": "ch12-f08", "type": "fill", "tags": ["聚合", "轴向"],
     "q": "补全代码，使输出为每一行的和（[ 3 12]）。",
     "code": "import numpy as np\nm = np.arange(6).reshape(2, 3)\nprint(m.sum(axis=___))",
     "answer": "1",
     "out": "[ 3 12]",
     "explain": "axis=1 沿行方向求和：0+1+2=3，3+4+5=12。"},
    {"id": "ch12-f09", "type": "fill", "tags": ["转置", "矩阵"],
     "q": "补全代码，使输出为 A 与 A 的转置的矩阵乘积。",
     "code": "import numpy as np\nA = np.arange(4).reshape(2, 2)\nprint(A.dot(A.___))",
     "answer": "T",
     "out": "[[ 1  3]\n [ 3 13]]",
     "explain": "A.T 是转置，A.dot(A.T) 是 A 与 A 的转置相乘：[[0,1],[2,3]] @ [[0,2],[1,3]] = [[1,3],[3,13]]。"},
    {"id": "ch12-f10", "type": "fill", "tags": ["聚合", "平均值"],
     "q": "补全代码，使输出为每一列的平均值 [2. 3.]。",
     "code": "import numpy as np\nm = np.array([[1, 2], [3, 4]])\nprint(m.mean(axis=___))",
     "answer": "0",
     "out": "[2. 3.]",
     "explain": "axis=0 对每一列求平均：(1+3)/2=2.0，(2+4)/2=3.0；mean 的结果是浮点数组。"},
]
