# -*- coding: utf-8 -*-
"""第 13 章：Matplotlib 画图（内容来自老师 PPT Chapter 13 Matplotlib 库的使用）。

注意：验算用的 Python 没有安装 matplotlib，所以本章所有画图代码都标了
"no_run": True，跳过真实运行；题目也全部是选择题。
"""

CHAPTER = {
    "id": 13,
    "title": "Matplotlib 画图",
    "title_en": "Matplotlib",
    "ready": True,
    "sections": [
        {
            "h": "Matplotlib 和 pyplot",
            "p": "Matplotlib 是非常强大的二维绘图库，和 NumPy 同属 SciPy 科学计算生态系统，两个库能无缝连接。"
                 "它有两个常用绘图子模块：pyplot（用简单的函数就能画各种图）和 pylab（用法和 pyplot 类似）。"
                 "平时用 pyplot，惯用的导入写法是 import matplotlib.pyplot as plt，plt 是约定俗成的别名。"
                 "代码里要导入 matplotlib，必须在电脑上装好 matplotlib 包（pip install matplotlib）。",
            "code": """import matplotlib.pyplot as plt

x = [1, 2, 3]
y = [2, 4, 6]
plt.plot(x, y)
plt.show()""",
            "out": "（弹出窗口，显示图形）",
            "no_run": True,
        },
        {
            "h": "最简的 plot 与 show",
            "p": "plot() 是 pyplot 里最基本的绘图函数。plt.plot([1, 2, 3]) 只给一组数时，"
                 "把它当作 y 值，x 默认取 0、1、2（也就是 0 到 n-1）。默认把点用实线连起来，"
                 "所以画出来是一条折线。画完必须调用 plt.show()，图才会显示在窗口里。",
            "code": """import matplotlib.pyplot as plt

plt.plot([1, 2, 3])   # 只有一组数：当作 y，x 默认是 0、1、2
plt.show()""",
            "out": "（弹出窗口，显示一条从 (0,1) 到 (2,3) 的折线）",
            "no_run": True,
        },
        {
            "h": "颜色、线型、点标记（格式字符串）",
            "p": "plot(x, y, \"格式字符串\") 的第三个参数可以同时指定颜色、点标记和线型，三部分顺序不限。"
                 "颜色：r 红、g 绿、b 蓝、c 青、m 品红、y 黄、k 黑、w 白。"
                 "点标记：o 圆点、* 星形、s 方块、^ 上三角、v 下三角、+ 加号。"
                 "线型：- 实线、-- 虚线、: 点线、-. 点划线。"
                 "例如 PPT 里的 \"r*:\" 是红色 + 星形标记 + 点线，\"ro--\" 是红色 + 圆点 + 虚线，"
                 "\"gv:\" 是绿色 + 下三角 + 点线，\"bs-\" 是蓝色 + 方块 + 实线。",
            "code": """import matplotlib.pyplot as plt

x = list(range(10))
y = [v ** 2 for v in x]
plt.plot(x, y, "r*:")   # 红色、星形标记、点线
plt.show()""",
            "out": "（弹出窗口，显示弯弯的抛物线，线上带红色星号）",
            "no_run": True,
        },
        {
            "h": "一个坐标系画多条线",
            "p": "一个 plot() 可以按“x1, y1, 格式, x2, y2, 格式, …”的顺序一次传进多组数据，"
                 "画出多条风格不同的曲线；也可以多次调用 plot()，它们会画在同一个坐标系里。"
                 "PPT 里的例子：plt.plot(x, y1, \"ro--\", x, y2, \"gv:\", x, y3, \"bs-\")。",
            "code": """import matplotlib.pyplot as plt

x = list(range(10))
y1 = x
y2 = [2 * v for v in x]
y3 = [3 * v for v in x]
plt.plot(x, y1, "ro--", x, y2, "gv:", x, y3, "bs-")
plt.show()""",
            "out": "（弹出窗口，显示红/绿/蓝三条直线）",
            "no_run": True,
        },
        {
            "h": "坐标轴范围、刻度和比例",
            "p": "axis(\"scaled\") 让 x 轴和 y 轴按实际比例显示（等比例）；"
                 "xlim(下, 上) 和 ylim(下, 上) 设置坐标轴显示的范围；"
                 "xticks([刻度…]) 指定 x 轴的刻度位置，yticks([刻度…], [标签…]) 还能把刻度文字换成自定义标签"
                 "（两个列表的个数要一样，比如 5 对应 \"a\"、10 对应 \"b\"）。"
                 "yticks() 不带参数调用会返回（刻度值数组, 标签列表）。",
            "code": """import matplotlib.pyplot as plt

x = list(range(10))
y1 = x
y2 = [2 * v for v in x]
y3 = [3 * v for v in x]
plt.plot(x, y1, "ro--", x, y2, "gv:", x, y3, "bs-")
plt.axis("scaled")          # x、y 轴按实际比例显示
plt.xlim(0, 10)             # x 轴的显示区间
plt.ylim(0, 30)             # y 轴的显示区间
plt.xticks([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
plt.yticks([5, 10, 15, 20, 25, 30], ["a", "b", "c", "d", "e", "f"])
plt.show()""",
            "out": "（弹出窗口；y 轴刻度标签显示成 a～f）",
            "no_run": True,
        },
        {
            "h": "标题、轴标签、图例、文字",
            "p": "title(\"标题\") 设置图的标题；xlabel(\"…\")、ylabel(\"…\") 设置 x 轴、y 轴的标签；"
                 "legend() 添加图例。图例有两种常见写法：在 plot() 里写 label=\"y1=x\"，再调用 plt.legend()，"
                 "或者 plt.legend([\"y1=x\", \"y2=2x\", \"y3=3x\"]) 直接给标签列表——列表顺序要和画线的顺序一致。"
                 "text(x, y, \"文字\") 在坐标 (x, y) 处写一段文字。",
            "code": """import matplotlib.pyplot as plt

x = list(range(10))
plt.plot(x, x, label="y1=x")
plt.plot(x, [2 * v for v in x], label="y2=2x")
plt.plot(x, [3 * v for v in x], label="y3=3x")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("TITLE")
plt.text(4, 2, "TEXT")       # 在坐标 (4, 2) 处写字
plt.legend()                 # 按 plot 里的 label 生成图例
plt.show()""",
            "out": "（弹出窗口，带标题、轴标签、图例和一处文字）",
            "no_run": True,
        },
        {
            "h": "中文显示：设置中文字体",
            "p": "Matplotlib 默认字体里没有中文，标题和轴标签里的中文会变成方框。PPT 里的做法是："
                 "① 全局设置字体，matplotlib.rcParams['font.family'] = 'kaiti'；"
                 "② 给单个文字用 fontproperties 参数指定字体，比如 plt.title(\"坐标系标题\", fontproperties=\"Simhei\")。"
                 "现在更常见的写法是 plt.rcParams[\"font.sans-serif\"] = [\"SimHei\"]，"
                 "再配 plt.rcParams[\"axes.unicode_minus\"] = False 让负号正常显示。"
                 "字体名要和电脑上装的字体一致（Windows 常见 SimHei、Microsoft YaHei、KaiTi，Mac 可能没有），"
                 "找不到时会退回默认字体。",
            "code": """import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams["font.family"] = "KaiTi"     # 全局用楷体
plt.plot([1, 2, 4], [1, 2, 3])
plt.title("坐标系标题", fontproperties="SimHei")
plt.xlabel("时间(s)")
plt.ylabel("范围(m)")
plt.show()""",
            "out": "（弹出窗口，标题和坐标轴显示中文）",
            "no_run": True,
        },
        {
            "h": "常用图形：bar / barh / scatter / pie / hist",
            "p": "bar(x, height) 画竖向柱状图，barh(y, width) 画横向柱状图；scatter(x, y) 画散点图（只画点、不连线）；"
                 "pie(data, labels=..., explode=..., autopct='%.2f%%') 画饼图，explode 让某块扇区离开圆心（如 (0, 0.1, 0, 0)），"
                 "autopct 在扇区上显示百分比；hist(data, bins=...) 画直方图，把数据分成若干区间、统计每个区间里的个数。"
                 "PPT 第 12～14 页有柱状图、散点图、饼图的例子，第 16 页还有横向柱状图 barh。",
            "code": """import matplotlib.pyplot as plt

x = list(range(7))
height = [3, 4, 7, 6, 2, 8, 9]
plt.bar(x, height)
plt.show()""",
            "out": "（弹出窗口，显示 7 根柱子）",
            "no_run": True,
        },
        {
            "h": "subplot 子图",
            "p": "subplot(行数, 列数, 第几块) 把画布分成网格，并在指定的那一块里作图。"
                 "编号从 1 开始，按从左到右、从上到下的顺序数。调用 subplot 之后的 plot / bar / scatter 等都画在当前这一块，"
                 "直到下一次调用 subplot 切换。PPT 第 16 页的例子把 2×2 的四块分别画成柱状图、折线图、散点图和横向柱状图。",
            "code": """import matplotlib.pyplot as plt

data = [3, 4, 7, 6, 2, 8, 9]
plt.subplot(2, 2, 1)
plt.bar(range(7), data)
plt.subplot(2, 2, 2)
plt.plot(range(7), data)
plt.subplot(2, 2, 3)
plt.scatter(range(7), data)
plt.subplot(2, 2, 4)
plt.barh(range(7), data)
plt.show()""",
            "out": "（弹出窗口，显示 2×2 共四块子图）",
            "no_run": True,
        },
        {
            "h": "保存图片 savefig 与常见坑",
            "p": "savefig(\"figure.png\") 把当前图形保存成图片文件，支持 png、pdf、svg 等格式，存到当前目录。"
                 "savefig 一般写在 show() 之前更稳妥（有些环境里 show() 之后画布会被清空）。"
                 "常见坑：忘了 plt.show()，图不显示；plt.legend([...]) 的标签个数和线条数对不上，图例配错；"
                 "中文没设字体，显示成方框；想重画一张干净的图可以用 plt.clf() 清空当前画布。",
            "code": """import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [1, 4, 9, 16]
plt.plot(x, y, "bo-")
plt.title("Save me")
plt.savefig("line.png")     # 保存到当前目录
plt.show()""",
            "out": "（弹出窗口；同时当前目录下多出 line.png）",
            "no_run": True,
        },
    ],
    "examples": [
        {"title": "带标记的折线图", "code": """import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [1, 4, 9, 16]
plt.plot(x, y, "go--")
plt.show()""",
         "out": "（弹出窗口，显示绿色圆点虚线）",
         "note": "g 绿色、o 圆点标记、-- 虚线。格式字符串三部分可以按任意顺序写。",
         "no_run": True},
        {"title": "三条线 + 图例", "code": """import matplotlib.pyplot as plt

x = list(range(10))
y1 = x
y2 = [2 * v for v in x]
y3 = [3 * v for v in x]
plt.plot(x, y1, "ro--", label="y1=x")
plt.plot(x, y2, "gv:", label="y2=2x")
plt.plot(x, y3, "bs-", label="y3=3x")
plt.title("Three lines")
plt.legend()
plt.show()""",
         "out": "（弹出窗口，三条直线，右上角有图例）",
         "note": "每条线在 plot 里写 label，最后 plt.legend() 就能自动生成图例，不用担心顺序。",
         "no_run": True},
        {"title": "饼图 pie", "code": """import matplotlib.pyplot as plt

labels = ["Class-A", "Class-B", "Class-C", "Class-D"]
data = [15, 30, 45, 10]
explode = (0, 0.1, 0, 0)
plt.pie(data, explode=explode, labels=labels, autopct="%.2f%%")
plt.show()""",
         "out": "（弹出窗口，四块扇区，Class-B 那块被拉出来一点）",
         "note": "explode 里对应位置写 0.1 的扇区会离开圆心；autopct='%.2f%%' 显示保留两位小数的百分比。",
         "no_run": True},
        {"title": "散点图 scatter", "code": """import matplotlib.pyplot as plt

x = list(range(7))
y = [3, 4, 7, 6, 2, 8, 9]
plt.scatter(x, y)
plt.title("Scatter")
plt.xlabel("x")
plt.ylabel("y")
plt.show()""",
         "out": "（弹出窗口，只有 7 个点，点之间没有连线）",
         "note": "scatter 只画点；用 plot(x, y, \"o\") 虽然也有点，但默认还会用线连起来。",
         "no_run": True},
        {"title": "直方图 hist", "code": """import matplotlib.pyplot as plt

scores = [55, 62, 67, 71, 74, 78, 81, 85, 88, 90, 93, 96]
plt.hist(scores, bins=5)
plt.show()""",
         "out": "（弹出窗口，显示 5 根高度不一的柱子）",
         "note": "bins=5 表示把数据范围分成 5 个区间，柱子高度是该区间里有多少个数。",
         "no_run": True},
        {"title": "subplot：一张图里画两块", "code": """import matplotlib.pyplot as plt

x = [0, 1, 2]
plt.subplot(1, 2, 1)
plt.bar(x, [3, 7, 5])
plt.title("bar")
plt.subplot(1, 2, 2)
plt.pie([3, 7, 5], labels=["A", "B", "C"])
plt.title("pie")
plt.show()""",
         "out": "（弹出窗口，左边柱状图、右边饼图）",
         "note": "1 行 2 列：subplot(1, 2, 1) 是左边，subplot(1, 2, 2) 是右边。",
         "no_run": True},
        {"title": "PPT 作业：同一张图里画五条线", "code": """import matplotlib.pyplot as plt

x = [1, 2, 3]
y1 = [1, 5, 0]
y2 = [1, -1, 6]
y3 = [4, 3, 0]
y4 = [-4, 0, 5]
y5 = [5, 13, 6]
plt.plot(x, y1, "ro-", x, y2, "g--", x, y3, "bs-", x, y4, "m^:", x, y5, "k*-")
plt.xlabel("x")
plt.ylabel("y")
plt.legend(["y1", "y2", "y3", "y4", "y5"])
plt.show()""",
         "out": "（弹出窗口，五条不同颜色和样式的折线）",
         "note": "PPT 最后一页的作业数据。五组 x, y, 格式交替写进同一个 plot；legend 的标签顺序要和画线顺序一致。",
         "no_run": True},
    ],
}

QUESTIONS = [
    {"id": "ch13-q01", "type": "choice", "tags": ["Matplotlib", "pyplot"],
     "q": "在 Matplotlib 里画图，最常用的导入语句是？",
     "options": ["import matplotlib.pyplot as plt", "import pyplot as plt",
                 "from matplotlib import plt", "import plt"],
     "answer": 0,
     "explain": "pyplot 是 matplotlib 的绘图子模块，惯用别名 plt，所以是 import matplotlib.pyplot as plt。"},
    {"id": "ch13-q02", "type": "choice", "tags": ["Matplotlib", "show"],
     "q": "plt.show() 的作用是？",
     "options": ["把当前图形保存成图片文件", "把图显示出来（弹出绘图窗口）",
                 "清空当前画布", "生成一张数据表格"],
     "answer": 1,
     "explain": "show() 负责把图显示出来；保存图片是 savefig()，清空画布是 clf()。"},
    {"id": "ch13-q03", "type": "choice", "tags": ["plot", "坐标轴"],
     "q": "执行 plt.plot([1, 2, 3])（只给一组数据）时，横坐标 x 默认取什么？",
     "options": ["[1, 2, 3]", "[0, 1, 2]", "[0, 1, 2, 3]", "必须同时给 x，否则报错"],
     "answer": 1,
     "explain": "只给一组数据时把它当作 y，x 默认取 0 到 n-1；这里 n=3，所以 x 是 0、1、2。"},
    {"id": "ch13-q04", "type": "choice", "tags": ["颜色", "plot"],
     "q": "plt.plot(x, y, \"ro--\") 中，字符 r 表示什么？",
     "options": ["红色", "虚线", "圆点标记", "点线"],
     "answer": 0,
     "explain": "格式字符串里 r 是红色、o 是圆点标记、-- 是虚线，三部分各管一件事。"},
    {"id": "ch13-q05", "type": "choice", "tags": ["标记", "plot"],
     "q": "格式字符串 \"bs-\" 里，字符 s 表示什么？",
     "options": ["实线", "方块形标记", "散点图", "蓝色"],
     "answer": 1,
     "explain": "s 是方形（square）标记；b 是蓝色，- 是实线。"},
    {"id": "ch13-q06", "type": "choice", "tags": ["线型", "plot"],
     "q": "下面哪个线型字符表示虚线？",
     "options": ["-", "--", ":", "-."],
     "answer": 1,
     "explain": "- 是实线，-- 是虚线，: 是点线，-. 是点划线。"},
    {"id": "ch13-q07", "type": "choice", "tags": ["线型", "标记"],
     "q": "plt.plot(x, y, \"g^:\") 画出来的曲线是什么样？",
     "options": ["绿色、三角形标记、点线", "绿色、圆点标记、虚线",
                 "蓝色、三角形标记、点线", "绿色、星形标记、点划线"],
     "answer": 0,
     "explain": "g 绿色、^ 上三角标记、: 点线。格式字符串里三部分的顺序可以互换。"},
    {"id": "ch13-q08", "type": "choice", "tags": ["标题", "坐标轴"],
     "q": "想给图加一个标题，用哪个函数？",
     "options": ["plt.xlabel()", "plt.title()", "plt.name()", "plt.heading()"],
     "answer": 1,
     "explain": "title() 设图标题；xlabel()、ylabel() 设坐标轴标签。"},
    {"id": "ch13-q09", "type": "choice", "tags": ["坐标轴", "xlabel"],
     "q": "给 x 轴加上标签 \"时间(s)\"，正确写法是？",
     "options": ["plt.xlabel(\"时间(s)\")", "plt.title(\"时间(s)\")",
                 "plt.xticks(\"时间(s)\")", "plt.ylabel(\"时间(s)\")"],
     "answer": 0,
     "explain": "xlabel 设 x 轴标签，ylabel 设 y 轴标签；xticks 是设刻度位置的。"},
    {"id": "ch13-q10", "type": "choice", "tags": ["图例", "legend"],
     "q": "添加图例用哪个函数？",
     "options": ["plt.legend()", "plt.lebel()", "plt.label()", "plt.key()"],
     "answer": 0,
     "explain": "legend() 添加图例。常见写法：plot 里写 label=\"y1=x\" 再 plt.legend()，"
                "或 plt.legend([\"y1=x\", \"y2=2x\"]) 直接给标签列表。"},
    {"id": "ch13-q11", "type": "choice", "tags": ["subplot", "子图"],
     "q": "plt.subplot(2, 3, 4) 表示什么？",
     "options": ["总共有 2×3 块子图，现在在第 4 块上画",
                 "总共有 3×2 块子图，现在在第 4 块上画",
                 "总共有 2×4 块子图，现在在第 3 块上画",
                 "要画 2×3×4=24 条曲线"],
     "answer": 0,
     "explain": "subplot(行数, 列数, 编号)：编号从 1 开始，按从左到右、从上到下的顺序数。"},
    {"id": "ch13-q12", "type": "choice", "tags": ["柱状图", "bar"],
     "q": "plt.bar(x, height) 用来画什么图？",
     "options": ["折线图", "柱状图", "散点图", "饼图"],
     "answer": 1,
     "explain": "bar 画竖向柱状图，barh 画横向柱状图。"},
    {"id": "ch13-q13", "type": "choice", "tags": ["散点图", "scatter"],
     "q": "要画散点图（只显示点、不连线），应该用哪个函数？",
     "options": ["plt.plot(x, y)", "plt.bar(x, y)", "plt.scatter(x, y)", "plt.pie(x, y)"],
     "answer": 2,
     "explain": "scatter(x, y) 画散点图；plot(x, y) 默认会用线把点连起来。"},
    {"id": "ch13-q14", "type": "choice", "tags": ["饼图", "pie"],
     "q": "饼图 plt.pie(...) 里，autopct='%.2f%%' 的作用是？",
     "options": ["让扇区散开", "在每块扇区上显示百分比（保留两位小数）",
                 "设置每块扇区的文字标签", "设置饼图的半径"],
     "answer": 1,
     "explain": "autopct 控制百分比显示格式，%% 输出一个百分号；标签用 labels，扇区离开圆心用 explode。"},
    {"id": "ch13-q15", "type": "choice", "tags": ["饼图", "pie"],
     "q": "饼图里想让某一块扇区离开圆心、突出显示，应该传哪个参数？",
     "options": ["labels", "explode", "autopct", "bins"],
     "answer": 1,
     "explain": "explode 里对应位置写小数（如 0.1），那块扇区就往外移一点，例如 (0, 0.1, 0, 0)。"},
    {"id": "ch13-q16", "type": "choice", "tags": ["保存图片", "savefig"],
     "q": "把画好的图保存成图片文件，用哪个函数？",
     "options": ["plt.show(\"a.png\")", "plt.savefig(\"a.png\")",
                 "plt.write(\"a.png\")", "plt.image(\"a.png\")"],
     "answer": 1,
     "explain": "savefig(\"a.png\") 把当前图形保存到当前目录；一般写在 show() 之前。"},
    {"id": "ch13-q17", "type": "choice", "tags": ["坐标轴", "axis"],
     "q": "plt.axis(\"scaled\") 的作用是？",
     "options": ["让 x 轴和 y 轴按实际比例显示（等比例）", "把纵轴改成对数刻度",
                 "只画坐标轴、不画数据", "修改图的标题"],
     "answer": 0,
     "explain": "PPT 第 10 页用它让横轴、纵轴的单位长度一样，这样角度和形状才不变形。"},
    {"id": "ch13-q18", "type": "choice", "tags": ["坐标轴", "xlim"],
     "q": "把 x 轴的显示范围设成 0 到 10，正确写法是？",
     "options": ["plt.xlim(0, 10)", "plt.ylim(0, 10)", "plt.xticks(0, 10)", "plt.axis(0, 10)"],
     "answer": 0,
     "explain": "xlim(下限, 上限) 设 x 轴范围，ylim 设 y 轴范围。"},
    {"id": "ch13-q19", "type": "choice", "tags": ["坐标轴", "刻度"],
     "q": "plt.yticks([5, 10, 15], [\"a\", \"b\", \"c\"]) 的作用是？",
     "options": ["把 y 轴范围设成 5 到 15", "在 y=5、10、15 的位置放刻度，并把这些刻度标成 a、b、c",
                 "在坐标 (5, a) 处写文字", "给 y 轴加标题"],
     "answer": 1,
     "explain": "yticks(刻度位置, 刻度标签)：两个列表的个数要一样，5 对应 a、10 对应 b、15 对应 c。"},
    {"id": "ch13-q20", "type": "choice", "tags": ["中文显示", "字体"],
     "q": "plt.title(\"坐标系标题\") 里的中文显示成方框，PPT 里给出的解决办法是？",
     "options": ["把标题改成英文", "设置中文字体，例如 matplotlib.rcParams['font.family']='kaiti'，"
                 "或在 title 里加 fontproperties 参数", "加上 plt.show()", "把 title 换成 text"],
     "answer": 1,
     "explain": "默认字体里没有中文，要设中文字体或给这段文字单独指定 fontproperties。字体必须是电脑上装了的。"},
    {"id": "ch13-q21", "type": "choice", "tags": ["文字", "text"],
     "q": "plt.text(4, 2, \"TEXT\") 的作用是？",
     "options": ["在坐标 (4, 2) 处写上文字 TEXT", "把 x 轴范围设成 4、y 轴范围设成 2",
                 "在 (4, 2) 处画一个点", "把图的标题设成 TEXT"],
     "answer": 0,
     "explain": "text(x, y, 字符串) 在数据坐标 (x, y) 的位置写字。"},
    {"id": "ch13-q22", "type": "choice", "tags": ["plot", "多条曲线"],
     "q": "在同一个坐标系里画三条线，下面哪种写法是对的？",
     "options": ["plt.plot(x, y1, \"ro--\", x, y2, \"gv:\", x, y3, \"bs-\")",
                 "plt.plot(x, y1, y2, y3)",
                 "plt.plot([x, y1, y2, y3])",
                 "同一张图只能调用一次 plot()，三条线没法画在一起"],
     "answer": 0,
     "explain": "一个 plot() 可以按 x1, y1, 格式, x2, y2, 格式… 的顺序接着写；也可以多次调用 plot()，"
                "多次调用会画在同一个坐标系里。"},
    {"id": "ch13-q23", "type": "choice", "tags": ["直方图", "hist"],
     "q": "plt.hist(data, bins=5) 画的是什么？",
     "options": ["把数据分成 5 个区间，统计每个区间里有多少个数（直方图）",
                 "画 5 条折线", "画 5 个饼图", "把数据排序后取前 5 个"],
     "answer": 0,
     "explain": "hist 是直方图，用来看数据分布；bins=5 表示分成 5 个区间，柱子高度是区间里的个数。"},
    {"id": "ch13-q24", "type": "choice", "tags": ["图例", "legend"],
     "q": "用 plt.legend([\"y1\", \"y2\", \"y3\"]) 直接给标签时，列表顺序要跟什么一致？",
     "options": ["和画线的顺序一致", "和 y 值从小到大排序后的顺序一致",
                 "和 x 轴刻度顺序相反", "随便什么顺序都可以"],
     "answer": 0,
     "explain": "legend 的标签是按列表顺序依次配给各条线的，所以要和画线的先后顺序一致；"
                "在 plot 里写 label 再 legend() 更不容易配错。"},
    {"id": "ch13-q25", "type": "choice", "tags": ["多条曲线", "绘图"],
     "q": "已经调用过 plt.plot(x, y1)，接着再调用 plt.plot(x, y2)（中间没有切换子图、也没有清空画布），结果会怎样？",
     "options": ["两条线会画在同一个坐标系里", "第二条线会覆盖掉第一条线",
                 "程序报错，一张图只能调一次 plot()", "会弹出两个独立的绘图窗口"],
     "answer": 0,
     "explain": "多次调用 plot() 会把线加到当前坐标系里；想分成不同子图要调用 subplot()，想清空重画用 clf()。"},
    {"id": "ch13-q26", "type": "choice", "tags": ["坐标轴", "纵轴标签"],
     "q": "给 y 轴加上标签 \"范围(m)\"，正确写法是？",
     "options": ["plt.ylabel(\"范围(m)\")", "plt.xlabel(\"范围(m)\")",
                 "plt.title(\"范围(m)\")", "plt.ylim(\"范围(m)\")"],
     "answer": 0,
     "explain": "ylabel 设 y 轴标签，xlabel 设 x 轴标签；ylim 设置的是 y 轴显示范围，不是标签。"},
    {"id": "ch13-q27", "type": "choice", "tags": ["坐标轴", "纵轴范围"],
     "q": "想把 y 轴的显示范围设为 0 到 30，正确写法是？",
     "options": ["plt.ylim(0, 30)", "plt.xlim(0, 30)", "plt.axis(\"scaled\")", "plt.yticks(0, 30)"],
     "answer": 0,
     "explain": "ylim(下限, 上限) 设置 y 轴范围；xlim 管 x 轴，yticks 设置的是刻度位置。"},
    {"id": "ch13-q28", "type": "choice", "tags": ["柱状图", "横向"],
     "q": "plt.barh(y, width) 画的是什么图？",
     "options": ["横向柱状图", "竖向柱状图", "散点图", "直方图"],
     "answer": 0,
     "explain": "bar 画竖向柱状图，barh（bar horizontal）画横向柱状图，PPT 第 16 页的第 4 块子图就是它。"},
    {"id": "ch13-q29", "type": "choice", "tags": ["颜色", "格式字符串"],
     "q": "格式字符串里的字符 k 表示哪种颜色？",
     "options": ["黑色", "青色", "品红色", "白色"],
     "answer": 0,
     "explain": "k 是黑色（black），用来和 b（蓝色 blue）区分；c 是青色、m 是品红、w 是白色。"},
    {"id": "ch13-q30", "type": "choice", "tags": ["标记", "星形"],
     "q": "格式字符串里的字符 * 表示什么？",
     "options": ["星形点标记", "乘号，表示做乘法", "点线线型", "实线线型"],
     "answer": 0,
     "explain": "* 是星形点标记，例如 \"r*:\" 表示红色、星形标记、点线；线型由 -、--、:、-. 表示。"},
    {"id": "ch13-q31", "type": "choice", "tags": ["线型", "点划线"],
     "q": "下面哪一个字符组合表示点划线？",
     "options": ["-.", "--", ":", "-"],
     "answer": 0,
     "explain": "- 是实线、-- 是虚线、: 是点线、-. 是点划线，注意 - 和 . 要写在一起。"},
    {"id": "ch13-q32", "type": "choice", "tags": ["格式字符串", "顺序"],
     "q": "关于格式字符串（如 \"ro--\"）里颜色、点标记、线型三部分的顺序，下面说法正确的是？",
     "options": ["三部分的顺序不限，\"ro--\" 和 \"--ro\" 效果相同",
                 "必须严格按“颜色、标记、线型”的先后顺序写",
                 "线型必须写在最前面", "只能写颜色和线型，不能同时写点标记"],
     "answer": 0,
     "explain": "格式字符串里颜色、点标记、线型三部分可以按任意顺序组合，\"ro--\" 和 \"--ro\" 都表示红色圆点虚线。"},
    {"id": "ch13-q33", "type": "choice", "tags": ["坐标轴", "横轴刻度"],
     "q": "plt.xticks([0, 1, 2, 3]) 的作用是？",
     "options": ["让 x 轴在 0、1、2、3 这几个位置显示刻度", "把 x 轴范围设成 0 到 3",
                 "在 x 轴上写出文字 0、1、2、3 四个点", "给 x 轴加一个叫 [0,1,2,3] 的标签"],
     "answer": 0,
     "explain": "xticks 传一个列表时，用它指定 x 轴上刻度所在的位置；设显示范围要用 xlim。"},
    {"id": "ch13-q34", "type": "choice", "tags": ["坐标轴", "刻度返回"],
     "q": "y_ticks, labels = plt.yticks()（不带参数调用）拿到的两个值分别是什么？",
     "options": ["y 轴的刻度值数组，和每个刻度对应的标签列表", "y 轴的下限，和 y 轴的上限",
                 "两条曲线的 y 数据，和它们的图例", "子图的行数，和列数"],
     "answer": 0,
     "explain": "yticks() 不带参数调用会返回（刻度值, 标签列表）；PPT 第 10 页就是用 y_ticks, labels = plt.yticks() 取出来的。"},
    {"id": "ch13-q35", "type": "choice", "tags": ["图例", "自动标签"],
     "q": "在 plot() 里写 label=\"y1=x\"，最后只调用 plt.legend()（不传参数），图例会显示什么？",
     "options": ["显示成 y1=x，自动使用各条线在 plot 里写的 label", "什么也不显示，legend() 必须传标签列表",
                 "显示成 x 轴的标签", "程序会报错，label 参数不存在"],
     "answer": 0,
     "explain": "在每条线的 plot 里写 label，再调用不带参数的 legend()，就会按 label 生成图例，不容易配错顺序。"},
    {"id": "ch13-q36", "type": "choice", "tags": ["保存图片", "顺序"],
     "q": "为什么一般把 plt.savefig() 写在 plt.show() 之前？",
     "options": ["有些环境里 show() 之后画布会被清空，先保存才稳妥", "savefig 不能保存已经画好的图，只能提前调用",
                 "show() 会把图片文件删掉", "savefig 写在 show() 后面会改变图的颜色"],
     "answer": 0,
     "explain": "先把图存下来再显示更稳妥；有些后端在 show() 之后画布会被清空，再 savefig 可能得到空白图。"},
    {"id": "ch13-q37", "type": "choice", "tags": ["清空画布", "clf"],
     "q": "画完一张图，想清空当前画布、重新画一张干净的图，应该调用哪个函数？",
     "options": ["plt.clf()", "plt.show()", "plt.savefig()", "plt.title()"],
     "answer": 0,
     "explain": "clf()（clear figure）清空当前画布上的内容；show() 只负责显示，savefig() 负责保存。"},
    {"id": "ch13-q38", "type": "choice", "tags": ["中文显示", "字体"],
     "q": "plt.title(\"坐标系标题\", fontproperties=\"Simhei\") 里的 fontproperties 参数起什么作用？",
     "options": ["只给这一个标题指定字体，不用改全局字体", "把图的标题内容改成 Simhei",
                 "设置 x 轴的刻度位置", "让图以黑白显示"],
     "answer": 0,
     "explain": "fontproperties 给单个文字对象指定字体（如 Simhei），只影响这一处；想全局生效可以用 matplotlib.rcParams['font.family']。"},
    {"id": "ch13-q39", "type": "choice", "tags": ["作业", "格式字符串"],
     "q": "PPT 作业里 y4 用的格式字符串是 \"m^:\"，画出来的线是什么样？",
     "options": ["品红色、上三角标记、点线", "品红色、圆点标记、虚线",
                 "青色、上三角标记、点线", "品红色、星形标记、点划线"],
     "answer": 0,
     "explain": "m 是品红、^ 是上三角、: 是点线；作业那行一共用五个不同风格的格式字符串画了 y1～y5 五条线。"},
    {"id": "ch13-q40", "type": "choice", "tags": ["Matplotlib", "绘图子模块"],
     "q": "Matplotlib 提供的两个常用绘图子模块是？",
     "options": ["pyplot 和 pylab", "numpy 和 pandas", "plot 和 show", "figure 和 savefig"],
     "answer": 0,
     "explain": "PPT 第 2 页：两个便捷的绘图子模块是 pyplot 和 pylab，用法类似；平时最常用的是 pyplot。"},
    {"id": "ch13-q41", "type": "choice", "tags": ["子图", "编号"],
     "q": "执行 plt.subplot(2, 2, 1) 并画完柱子后，再执行 plt.subplot(2, 2, 2) 继续画折线，这条折线会画在哪里？",
     "options": ["右上角那一块子图", "左上角那一块，跟柱子画在一起", "左下角那一块", "右下角那一块"],
     "answer": 0,
     "explain": "subplot 的编号从 1 开始，按从左到右、从上到下数：1 左上、2 右上、3 左下、4 右下；调用 subplot 会切换当前子图。"},
    {"id": "ch13-q42", "type": "choice", "tags": ["中文显示", "负号"],
     "q": "设好中文字体后，坐标轴上的负号显示成方框，通常加哪一句来修正？",
     "options": ["plt.rcParams[\"axes.unicode_minus\"] = False", "plt.rcParams[\"font.family\"] = \"black\"",
                 "plt.title(\"-\")", "plt.axis(\"scaled\")"],
     "answer": 0,
     "explain": "axes.unicode_minus=False 让负号改用普通减号显示，避免字体里没有 Unicode 负号时显示成方框。"},
]
