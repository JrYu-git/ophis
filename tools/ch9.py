# -*- coding: utf-8 -*-
"""第 9 章：函数（内容来自老师 PPT Chapter 9 / 10 Functions）。"""

CHAPTER = {
    "id": 9,
    "title": "函数",
    "title_en": "Functions",
    "ready": True,
    "sections": [
        {
            "h": "定义与调用函数",
            "p": "用 def 定义函数：def 函数名(形参):，冒号后缩进的代码就是函数体。"
                 "定义只是把代码装进这个名字里，并不执行；调用时写 函数名() 才会执行。"
                 "即使没有参数，调用时括号也不能省。函数也可以再被调用很多次。",
            "code": '''def greet_user():
    print("Hello!")


greet_user()
greet_user()''',
        },
        {
            "h": "位置参数：形参与实参",
            "p": "定义函数时括号里的 username 叫形参（parameter），是函数完成工作所需的信息；"
                 "调用时传进去的 'jesse' 叫实参（argument）。按位置传递的实参叫位置参数，"
                 "必须和定义时的形参顺序一致；顺序错了，值会落到别的参数上。",
            "code": '''def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('cat', 'harry')
describe_pet('harry', 'cat')''',
        },
        {
            "h": "关键字参数",
            "p": "关键字参数是“参数名=值”的形式，例如 describe_pet(pet_name='harry', animal_type='cat')。"
                 "因为名字写清楚了，顺序可以和定义时不同；参数名必须和定义时的形参名一致。"
                 "位置参数和关键字参数可以混用，但位置参数必须写在前面。",
            "code": '''def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(animal_type='cat', pet_name='harry')
describe_pet(pet_name='harry', animal_type='cat')''',
        },
        {
            "h": "默认值",
            "p": "定义时可以给参数一个默认值，例如 animal_type='dog'：调用时没传就使用默认值，"
                 "传了实参就忽略默认值。带默认值的参数必须写在所有不带默认值的参数后面，"
                 "否则会报 SyntaxError。调用时少传了必需的实参，Python 会报 TypeError"
                 "（missing required positional arguments）。",
            "code": '''def describe_pet(pet_name, animal_type='dog'):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(pet_name='willie')
describe_pet(pet_name='harry', animal_type='cat')''',
        },
        {
            "h": "返回值 return",
            "p": "return 把函数里的一个值送回调用它的地方，用变量接住才能稍后再用；只写函数名() "
                 "而不接返回值，结果就丢掉了。return 会立刻结束函数，它后面的代码不再执行。"
                 "没有 return 的函数返回 None，print() 只是显示，不等于返回。"
                 "函数也常被用来返回一个结果给调用处继续计算。",
            "code": '''def get_formatted_name(first_name, last_name):
    full_name = f"{first_name} {last_name}"
    return full_name.title()


musician = get_formatted_name('jimi', 'hendrix')
print(musician)


def say_hi():
    print("hi")


print(say_hi())''',
        },
        {
            "h": "让参数可选",
            "p": "把某个参数的默认值设为空字符串 ''，再在函数里用 if 判断它有没有被传入，"
                 "这个参数就变成可选的了。这样同一个函数既能处理只有名和姓的调用，"
                 "也能处理带中间名的调用。",
            "code": '''def get_formatted_name(first_name, last_name, middle_name=''):
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()

print(get_formatted_name('jimi', 'hendrix'))
print(get_formatted_name('john', 'hooker', 'lee'))''',
        },
        {
            "h": "传递任意数量的参数",
            "p": "在形参名前加一个 *，它能接收所有多出来的位置实参，并把它们放进一个元组。"
                 "参数名字可以自己取，比如 *toppings 或 *args。它一般放在参数列表最后；"
                 "如果同时还有普通参数，普通参数写在前面。"
                 "（补充：两个星号 **kwargs 则接收任意多个关键字参数，收集成字典。）",
            "code": '''def make_pizza(*toppings):
    print(toppings)
    print(len(toppings))

make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')


def make_pizza_size(size, *toppings):
    print(size, toppings)

make_pizza_size(12, 'pepperoni', 'onion')''',
        },
        {
            "h": "局部变量与 global",
            "p": "在函数里赋值的变量默认是局部变量：它只在函数内有意义，函数结束就消失，"
                 "和外层同名变量没有任何关系。函数里只是读取外层的变量是可以的；"
                 "但一旦在函数里给某个名字赋值，Python 就把它当成局部变量。"
                 "如果确实想修改函数外（全局）的变量，要在函数里用 global 名字 声明。"
                 "没写 global 就去改，会在函数里新建一个局部变量，外面的值不变；"
                 "如果赋值前先读它，还会报 UnboundLocalError。",
            "code": '''count = 0


def add_local():
    count = 100
    print("函数里:", count)


def add_global():
    global count
    count += 1


add_local()
print("外面:", count)
add_global()
add_global()
print("global 之后:", count)''',
        },
        {
            "h": "lambda 函数",
            "p": "lambda 用来在一行里定义简单的匿名函数，格式是 lambda 参数1, 参数2: 表达式，"
                 "表达式的值就是返回值，不用写 return。它常被用来把函数当参数传给 filter()、"
                 "sorted(key=...)、map() 等。filter(函数, 序列) 会对每个元素调用这个函数，"
                 "保留返回 True 的元素；在新版 Python 里 filter 返回的是迭代器，"
                 "要写 list(filter(...)) 才能直接看到列表。",
            "code": '''f = lambda x: x < 0
nums = [3, 5, -7, 4, -1, 0, -9]
print(list(filter(f, nums)))

double = lambda x, y: x * y
print(double(3, 4))
print(sorted([5, 2, 8], key=lambda n: -n))''',
        },
        {
            "h": "常见错误",
            "p": "① def 那一行漏了冒号，或者函数体没有缩进；② 调用时实参的个数、顺序不对，报 TypeError；"
                 "③ 把 print 当成 return，函数实际返回的是 None；"
                 "④ 带默认值的参数写在了不带默认值的参数前面，报 SyntaxError；"
                 "⑤ 默认值是列表或字典时，这个默认对象会被多次调用共用，通常用 None 作默认值，"
                 "在函数里再创建；⑥ 想改全局变量却忘了写 global。",
        },
    ],
    "examples": [
        {"title": "最小函数：定义与调用",
         "code": '''def greet_user():
    print("Hello!")


greet_user()''',
         "note": "def 定义，greet_user() 调用；不写括号就不会执行。"},
        {"title": "位置参数：顺序很关键",
         "code": '''def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet('cat', 'harry')
describe_pet('harry', 'cat')''',
         "note": "同样两个实参，换一下位置意思就变了；Python 只按位置对号入座。"},
        {"title": "默认参数：宠物默认是 dog",
         "code": '''def describe_pet(pet_name, animal_type='dog'):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet(pet_name='willie')
describe_pet(pet_name='harry', animal_type='cat')''',
         "note": "第二次调用显式传了 animal_type，默认值 dog 被忽略。"},
        {"title": "return 把结果送回调用处",
         "code": '''def get_formatted_name(first_name, last_name):
    full_name = f"{first_name} {last_name}"
    return full_name.title()


musician = get_formatted_name('jimi', 'hendrix')
print(musician)''',
         "note": "return 给的是值，可以用变量接住；如果只写 get_formatted_name(...) 不接，就浪费了。"},
        {"title": "*toppings 接收任意多个配料",
         "code": '''def make_pizza(*toppings):
    print(toppings)


make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')''',
         "note": "不管传几个实参，都会被收集进一个元组，所以打印出来带圆括号。"},
        {"title": "局部变量和 global",
         "code": '''count = 0


def add_local():
    count = 100
    print("函数里:", count)


def add_global():
    global count
    count += 1


add_local()
print("外面:", count)
add_global()
add_global()
print("global 之后:", count)''',
         "note": "add_local 里的 count 是局部变量，不影响外面；add_global 用 global 声明后改的是同一个 count。"},
        {"title": "lambda 配合 filter 输出负数",
         "code": '''f = lambda x: x < 0
nums = [3, 5, -7, 4, -1, 0, -9]
for i in filter(f, nums):
    print(i)''',
         "note": "filter 会把每个元素传给 f，保留 f 返回 True 的元素；新版 Python 里直接 for 遍历最稳妥。"},
    ],
}

QUESTIONS = [
    # ---------------- 选择题 ----------------
    {"id": "ch9-q01", "type": "choice", "tags": ["函数", "定义"],
     "q": "在 Python 中定义函数用哪个关键字？",
     "options": ["function", "def", "func", "lambda"], "answer": 1,
     "explain": "def 用来定义函数；lambda 用来定义简单的匿名函数。"},
    {"id": "ch9-q02", "type": "choice", "tags": ["函数", "参数"],
     "q": "定义 def greet_user(username): 时，括号里的 username 叫什么？",
     "options": ["实参（argument）", "形参（parameter）", "返回值", "函数名"], "answer": 1,
     "explain": "定义函数时声明、用来接收信息的叫形参；调用时真正传进去的值叫实参。"},
    {"id": "ch9-q03", "type": "choice", "tags": ["函数", "位置参数"],
     "q": "def describe_pet(animal_type, pet_name) 定义好后，调用 describe_pet('cat', 'harry')，animal_type 的值是？",
     "options": ["'cat'", "'harry'", "None", "两个值都给它"], "answer": 0,
     "explain": "位置参数按顺序对应形参：第一个实参 'cat' 给第一个形参 animal_type。"},
    {"id": "ch9-q04", "type": "choice", "tags": ["函数", "关键字参数"],
     "q": "关于关键字参数，下面说法正确的是？",
     "options": ["必须严格按定义时的顺序写",
                 "可以按任意顺序写，只要参数名写对",
                 "关键字参数不能和位置参数一起用",
                 "关键字参数只能用于默认参数"], "answer": 1,
     "explain": "关键字参数靠名字对应形参，所以顺序可以不同；它也可以和位置参数混用（位置参数在前）。"},
    {"id": "ch9-q05", "type": "choice", "tags": ["函数", "默认值"],
     "q": "def f(a, b=2): return a + b，调用 f(5) 的结果是？",
     "options": ["5", "7", "52", "报错，缺少参数 b"], "answer": 1,
     "explain": "没传 b 时使用默认值 2，所以 5 + 2 = 7。"},
    {"id": "ch9-q06", "type": "choice", "tags": ["函数", "默认值"],
     "q": "下面哪个函数定义会报 SyntaxError？",
     "options": ["def f(a, b=1): ...", "def f(a=1, b=2): ...",
                 "def f(a, b=1, c=2): ...", "def f(a=1, b): ..."], "answer": 3,
     "explain": "带默认值的参数必须放在不带默认值的参数后面，def f(a=1, b) 把顺序写反了。"},
    {"id": "ch9-q07", "type": "choice", "tags": ["函数", "返回值"],
     "q": "一个函数里没有写 return 语句，调用它得到的返回值是？",
     "options": ["0", "None", "空字符串", "会报错"], "answer": 1,
     "explain": "没有 return 的函数默认返回 None。"},
    {"id": "ch9-q08", "type": "choice", "tags": ["函数", "返回值"],
     "q": "return 语句的作用是？",
     "options": ["在屏幕上打印一个值",
                 "把值送回调用处，并立刻结束这个函数",
                 "结束整个程序",
                 "把值存进函数名里"], "answer": 1,
     "explain": "return 把值交还给调用者，同时马上结束函数；return 后面的代码不会执行。"},
    {"id": "ch9-q09", "type": "choice", "tags": ["函数", "不定参数"],
     "q": "def f(*args): print(args)，调用 f(1, 2) 时 args 是什么？",
     "options": ["列表 [1, 2]", "元组 (1, 2)", "字典 {'a': 1, 'b': 2}", "数字 3"], "answer": 1,
     "explain": "* 会把多出来的位置实参收集成一个元组。"},
    {"id": "ch9-q10", "type": "choice", "tags": ["函数", "局部变量"],
     "q": "x = 1 之后，在函数里写 x = 5（没写 global），结果是？",
     "options": ["外面的 x 也变成 5", "只在函数里创建/修改局部变量，外面的 x 还是 1",
                 "报 SyntaxError", "把全局的 x 删掉"], "answer": 1,
     "explain": "函数里赋值的变量默认是局部变量，与外面同名的变量互不相干。"},
    {"id": "ch9-q11", "type": "choice", "tags": ["函数", "global"],
     "q": "想在函数里修改外面的全局变量 count，应该怎么做？",
     "options": ["在调用处写 global count",
                 "在函数里写 global count 再修改",
                 "把 count 改成大写 COUNT",
                 "只能靠 return 返回，没有办法修改"], "answer": 1,
     "explain": "在函数内用 global count 声明后，函数里的赋值才会改到全局的那个 count。"},
    {"id": "ch9-q12", "type": "choice", "tags": ["函数", "lambda"],
     "q": "下面哪个 lambda 写法是正确的（返回 x 的 2 倍）？",
     "options": ["lambda x: x * 2", "lambda x -> x * 2",
                 "def lambda(x): return x * 2", "lambda (x): x * 2"], "answer": 0,
     "explain": "lambda 的格式是 lambda 参数: 表达式，表达式前面是冒号，不能写 ->。"},
    {"id": "ch9-q13", "type": "choice", "tags": ["函数", "lambda"],
     "q": "filter(f, 序列) 做什么？",
     "options": ["对每个元素调用 f，保留 f 返回 True 的元素",
                 "对序列求和",
                 "把所有元素都变成 True",
                 "删除整个序列"], "answer": 0,
     "explain": "filter 把每个元素交给 f 判断，返回 True 的才留下；结果通常用 list() 或 for 取出来。"},
    {"id": "ch9-q14", "type": "choice", "tags": ["函数", "参数"],
     "q": "def f(a, b): 之后只调用 f(1)，会怎样？",
     "options": ["b 自动变成 None", "抛 TypeError，提示缺少必需的位置参数",
                 "b 自动变成 0", "1 会被同时传给 a 和 b"], "answer": 1,
     "explain": "a、b 都没有默认值，少传实参就是参数个数不对，Python 会报 TypeError。"},
    {"id": "ch9-q15", "type": "choice", "tags": ["函数", "调用"],
     "q": "定义 def greet(): print('hi') 之后，只写一行 greet（不带括号），会发生什么？",
     "options": ["执行并打印 hi", "不会执行，只是取到了函数这个对象",
                 "报 SyntaxError", "打印函数名 greet"], "answer": 1,
     "explain": "调用函数要写括号 greet()；不加括号只是引用函数本身，不会执行。"},
    # ---------------- 读代码写输出 ----------------
    {"id": "ch9-o01", "type": "output", "tags": ["函数", "调用"],
     "q": "下面这段代码输出什么？",
     "code": '''def greet_user():
    print("Hello!")

greet_user()''',
     "answer": "Hello!",
     "explain": "定义之后调用了一次 greet_user()，执行函数体里的 print。"},
    {"id": "ch9-o02", "type": "output", "tags": ["函数", "参数"],
     "q": "下面这段代码输出什么？",
     "code": '''def greet_user(username):
    print("Hello, " + username.title() + "!")

greet_user('jesse')''',
     "answer": "Hello, Jesse!",
     "explain": "实参 'jesse' 传给形参 username，title() 把首字母变成大写。"},
    {"id": "ch9-o03", "type": "output", "tags": ["函数", "默认值"],
     "q": "下面这段代码输出什么？",
     "code": '''def describe_pet(pet_name, animal_type='dog'):
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('willie')''',
     "answer": "I have a dog.\nMy dog's name is Willie.",
     "explain": "调用时没传 animal_type，使用默认值 dog。"},
    {"id": "ch9-o04", "type": "output", "tags": ["函数", "关键字参数"],
     "q": "下面这段代码输出什么？",
     "code": '''def make_shirt(size, message):
    print(f"这件 {size} 码的 T 恤印着：{message}")

make_shirt(message="Python", size="L")''',
     "answer": "这件 L 码的 T 恤印着：Python",
     "explain": "关键字参数按名字对应形参，写的顺序和定义时不同也没关系。"},
    {"id": "ch9-o05", "type": "output", "tags": ["函数", "返回值"],
     "q": "下面这段代码输出什么？",
     "code": '''def add(a, b):
    return a + b

result = add(3, 4)
print(result)
print(add(result, 10))''',
     "answer": "7\n17",
     "explain": "return 把 7 交给 result；再用 7 和 10 调用 add，返回 17。"},
    {"id": "ch9-o06", "type": "output", "tags": ["函数", "返回值"],
     "q": "下面这段代码输出什么？",
     "code": '''def f():
    print("A")
    return 1
    print("B")

print(f())''',
     "answer": "A\n1",
     "explain": "return 1 执行后函数立刻结束，后面的 print('B') 不会执行；外层的 print 再打印返回值 1。"},
    {"id": "ch9-o07", "type": "output", "tags": ["函数", "不定参数"],
     "q": "下面这段代码输出什么？",
     "code": '''def make_pizza(*toppings):
    print(toppings)

make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')''',
     "answer": "('pepperoni',)\n('mushrooms', 'green peppers', 'extra cheese')",
     "explain": "*toppings 把所有位置实参收集成元组，一个参数时元组末尾也有逗号。"},
    {"id": "ch9-o08", "type": "output", "tags": ["函数", "局部变量"],
     "q": "下面这段代码输出什么？",
     "code": '''x = 10

def f():
    x = 20
    return x

print(f(), x)''',
     "answer": "20 10",
     "explain": "函数里的 x = 20 是局部变量，返回 20；外面的 x 仍然是 10。"},
    {"id": "ch9-o09", "type": "output", "tags": ["函数", "global"],
     "q": "下面这段代码输出什么？",
     "code": '''count = 0

def add():
    global count
    count += 1

add()
add()
print(count)''',
     "answer": "2",
     "explain": "global 声明后，函数里的 count += 1 改的是全局的 count，调用两次得到 2。"},
    {"id": "ch9-o10", "type": "output", "tags": ["函数", "lambda"],
     "q": "下面这段代码输出什么？",
     "code": '''nums = [3, 5, -7, 4, -1, 0, -9]
print(list(filter(lambda x: x < 0, nums)))''',
     "answer": "[-7, -1, -9]",
     "explain": "lambda x: x < 0 只让负数返回 True 被保留，filter 返回迭代器，list() 转成列表打印。"},
    {"id": "ch9-o11", "type": "output", "tags": ["函数", "lambda"],
     "q": "下面这段代码输出什么？",
     "code": '''print(sorted([5, 2, 8], key=lambda n: -n))''',
     "answer": "[8, 5, 2]",
     "explain": "key 给每个元素取 -n 作排序依据，-8 < -5 < -2，所以按 8、5、2 的顺序排。"},
    # ---------------- 填空题 ----------------
    {"id": "ch9-f01", "type": "fill", "tags": ["函数", "定义"],
     "q": "把 ___ 补完整，定义一个会在被调用时打印 Hello! 的函数。",
     "code": '''___ greet_user():
    print("Hello!")

greet_user()''',
     "answer": "def", "out": "Hello!",
     "explain": "定义函数用关键字 def，后面是函数名和括号，行末要有冒号。"},
    {"id": "ch9-f02", "type": "fill", "tags": ["函数", "默认值"],
     "q": "把 ___ 补完整，让 animal_type 的默认值是 'dog'。",
     "code": '''def describe_pet(pet_name, animal_type=___):
    print(f"{animal_type}: {pet_name.title()}")

describe_pet("willie")''',
     "answer": ["'dog'", '"dog"'], "out": "dog: Willie",
     "explain": "默认值写在形参名后面，用等号连接；调用时不传就用它，所以只打印出 dog: Willie。"},
    {"id": "ch9-f03", "type": "fill", "tags": ["函数", "不定参数"],
     "q": "把 ___ 补完整，让函数能接收任意多个配料（多出来的实参收进元组）。",
     "code": '''def make_pizza(___toppings):
    print(toppings)

make_pizza("pepperoni", "cheese")''',
     "answer": "*", "out": "('pepperoni', 'cheese')",
     "explain": "在形参名前加 *，它就会接收所有位置实参并组成元组；不加 * 时传两个参数会报 TypeError。"},
    {"id": "ch9-f04", "type": "fill", "tags": ["函数", "global"],
     "q": "把 ___ 补完整，让函数修改外面的 count。",
     "code": '''count = 0

def add():
    ___ count
    count += 1

add()
print(count)''',
     "answer": "global", "out": "1",
     "explain": "函数里要用 global count 声明，count += 1 才会改到全局变量；否则会把它当局部变量而报 UnboundLocalError。"},
    {"id": "ch9-f05", "type": "fill", "tags": ["函数", "lambda"],
     "q": "把 ___ 补完整，只留下列表里的负数并打印出来。",
     "code": '''nums = [3, 5, -7, 4, -1, 0, -9]
print(list(filter(lambda x: ___, nums)))''',
     "answer": "x < 0", "out": "[-7, -1, -9]",
     "explain": "lambda x: x < 0 对每个元素判断是否为负数，filter 只保留返回 True 的元素。"},
    # ---------------- 新增选择题 ----------------
    {"id": "ch9-q16", "type": "choice", "tags": ["函数", "关键字参数"],
     "q": "定义 def describe_pet(animal_type, pet_name) 后，调用 describe_pet(animal_type='cat', name='harry') 会怎样？",
     "options": ["正常执行，参数按位置对应",
                 "抛 TypeError，提示 unexpected keyword argument 'name'",
                 "抛 SyntaxError",
                 "自动把 'harry' 传给 pet_name"], "answer": 1,
     "explain": "关键字参数的参数名必须和定义时的形参名一致；name 不是形参名，Python 会报 unexpected keyword argument。"},
    {"id": "ch9-q17", "type": "choice", "tags": ["函数", "关键字参数"],
     "q": "下面哪个调用会报 SyntaxError？",
     "options": ["describe_pet('cat', 'harry')",
                 "describe_pet(animal_type='cat', pet_name='harry')",
                 "describe_pet('cat', pet_name='harry')",
                 "describe_pet(animal_type='cat', 'harry')"], "answer": 3,
     "explain": "位置参数必须写在关键字参数前面；最后一种把位置实参 'harry' 放在了关键字参数后面，所以是语法错误。"},
    {"id": "ch9-q18", "type": "choice", "tags": ["函数", "默认值"],
     "q": "默认值写成列表（如 def f(items=[])）时，下面说法正确的是？",
     "options": ["每次调用都会新建一个空列表",
                 "这个默认列表只在定义函数时创建一次，多次调用会共用它",
                 "Python 不允许用列表作默认值",
                 "每次调用前会自动清空列表"], "answer": 1,
     "explain": "默认值是在定义函数时求值一次的，所以这个列表会被多次调用共用；需要新列表时通常用 None 作默认值，在函数里再创建。"},
    {"id": "ch9-q19", "type": "choice", "tags": ["函数", "global"],
     "q": "x = 10，函数 def show(): print(x) 里只读取 x、没有给它赋值。调用 show() 会怎样？",
     "options": ["打印 10，不用写 global", "必须写 global x 才能读取，否则报错",
                 "报 NameError", "打印 None"], "answer": 0,
     "explain": "只有在函数里给名字赋值，Python 才会把它当作局部变量；只是读取时可以到外层去找，不需要 global。"},
    {"id": "ch9-q20", "type": "choice", "tags": ["函数", "参数"],
     "q": "def f(a, b): ... 之后调用 f(1, 2, 3)，会怎样？",
     "options": ["正常执行，多出来的 3 被忽略",
                 "抛 TypeError，提示多了位置参数",
                 "自动把 1、2、3 收集进元组",
                 "报 SyntaxError"], "answer": 1,
     "explain": "形参只有两个，函数里也没有 *args，多传实参属于参数个数不对，Python 会抛 TypeError。"},
    {"id": "ch9-q21", "type": "choice", "tags": ["函数", "lambda"],
     "q": "关于 lambda 函数，下面说法正确的是？",
     "options": ["函数体是一个表达式，它的值自动作为返回值，不用写 return",
                 "lambda 里必须写 return",
                 "lambda 只能接受一个参数",
                 "lambda 必须先起名字才能使用"], "answer": 0,
     "explain": "lambda 的格式是 lambda 参数: 表达式，表达式的值就是返回值；它可以有多个参数，也可以直接作为参数传给 filter、sorted 等函数。"},
    # ---------------- 新增读代码写输出 ----------------
    {"id": "ch9-o12", "type": "output", "tags": ["函数", "lambda"],
     "q": "下面这段代码输出什么？",
     "code": '''def apply(func, x):
    return func(x)

print(apply(lambda n: n * n, 5))''',
     "answer": "25",
     "explain": "lambda 也是函数对象，被当作实参传给 apply；func(x) 调用它，5 * 5 得到 25。"},
    {"id": "ch9-o13", "type": "output", "tags": ["函数", "不定参数"],
     "q": "下面这段代码输出什么？",
     "code": '''def total(*nums):
    return sum(nums)

print(total(1, 2, 3))
print(total())''',
     "answer": "6\n0",
     "explain": "*nums 把多出来的位置实参收集成元组，sum 对元组求和；什么都不传时得到空元组 ()，sum(()) 为 0。"},
    {"id": "ch9-o14", "type": "output", "tags": ["函数", "默认值"],
     "q": "下面这段代码输出什么？",
     "code": '''def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("a"))
print(add_item("b"))''',
     "answer": "['a']\n['a', 'b']",
     "explain": "默认列表只在定义函数时创建一次，两次调用共用同一个列表：第一次变成 ['a']，第二次再添加 'b' 变成 ['a', 'b']。"},
    {"id": "ch9-o15", "type": "output", "tags": ["函数", "返回值"],
     "q": "下面这段代码输出什么？",
     "code": '''def say_hi():
    print("hi")

print(say_hi())''',
     "answer": "hi\nNone",
     "explain": "函数里的 print('hi') 先输出 hi；函数没有 return，返回值是 None，外层 print 再输出 None。print 只是显示，不等于返回。"},
    {"id": "ch9-o16", "type": "output", "tags": ["函数", "返回值"],
     "q": "下面这段代码输出什么？",
     "code": '''def check(n):
    if n > 0:
        return "正"
    print("非正")

print(check(3))
print(check(-1))''',
     "answer": "正\n非正\nNone",
     "explain": "check(3) 在 if 里 return '正' 并立刻结束函数；check(-1) 执行 print('非正')，但函数没有返回值，得到 None。外层两个 print 分别输出它们的返回值。"},
    {"id": "ch9-o17", "type": "output", "tags": ["函数", "返回值"],
     "q": "下面这段代码输出什么？",
     "code": '''def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([3, 1, 4])
print(low, high)''',
     "answer": "1 4",
     "explain": "return a, b 返回的是一个元组；调用处用两个变量接住，分别得到最小值和最大值；print 默认用空格分隔，输出 1 4。"},
    {"id": "ch9-o18", "type": "output", "tags": ["函数", "课后练习"],
     "q": "下面这段代码输出什么？",
     "code": '''def favorite_book(title):
    print(f"One of my favorite books is {title}.")

favorite_book("Alice in Wonderland")''',
     "answer": "One of my favorite books is Alice in Wonderland.",
     "explain": "这是 PPT 课后练习 1：形参 title 接收实参 'Alice in Wonderland'，放进 f-string 里打印，句号和空格都照写。"},
    # ---------------- 新增填空题 ----------------
    {"id": "ch9-f06", "type": "fill", "tags": ["函数", "关键字参数"],
     "q": "把 ___ 补完整，用关键字参数调用 describe_pet，打印出 cat: Harry。",
     "code": '''def describe_pet(animal_type, pet_name):
    print(f"{animal_type}: {pet_name.title()}")

describe_pet(___="cat", pet_name="harry")''',
     "answer": "animal_type", "out": "cat: Harry",
     "explain": "关键字参数的参数名必须和定义时的形参名一致，所以要写 animal_type；只要名字写对，顺序可以和定义时不同。"},
    {"id": "ch9-f07", "type": "fill", "tags": ["函数", "返回值"],
     "q": "把 ___ 补完整，让 add 把两数之和送回调用处，最终打印出 7。",
     "code": '''def add(a, b):
    ___ a + b

print(add(3, 4))''',
     "answer": "return", "out": "7",
     "explain": "return 把后面表达式的值送回调用处；只写 a + b 不会返回结果，函数仍会返回 None。"},
    {"id": "ch9-f08", "type": "fill", "tags": ["函数", "lambda"],
     "q": "把 ___ 补完整，让 avg 返回 a、b、c 三个数的平均值。",
     "code": '''avg = lambda a, b, c: ___
print(avg(2, 4, 6))''',
     "answer": "(a + b + c) / 3", "out": "4.0",
     "explain": "lambda 冒号后面的表达式就是函数体，它的值自动作为返回值；(2 + 4 + 6) / 3 得到 4.0。"},
    {"id": "ch9-f09", "type": "fill", "tags": ["函数", "不定参数"],
     "q": "把 ___ 补完整，让 make_pizza 既能接收 size，又能接收任意多个配料。",
     "code": '''def make_pizza(size, ___toppings):
    print(size, toppings)

make_pizza(12, "pepperoni", "onion")''',
     "answer": "*", "out": "12 ('pepperoni', 'onion')",
     "explain": "固定的普通参数写在前面，*toppings 接收后面所有位置实参并放进一个元组，所以 12 给 size，其余给 toppings。"},
    {"id": "ch9-f10", "type": "fill", "tags": ["函数", "返回值"],
     "q": "把 ___ 补完整，让 greet 调用 get_name 拿到全名，打印出 Hello, Jesse Smith。",
     "code": '''def get_name(first, last):
    return f"{first} {last}".title()

def greet(first, last):
    print("Hello, " + ___)

greet("jesse", "smith")''',
     "answer": "get_name(first, last)", "out": "Hello, Jesse Smith",
     "explain": "一个函数可以调用另一个函数并使用它的返回值；get_name 返回 title 后的 'Jesse Smith'，再拼到 Hello, 后面。"},
    {"id": "ch9-f11", "type": "fill", "tags": ["函数", "lambda"],
     "q": "把 ___ 补完整，用 lambda 按单词长度从短到长排序。",
     "code": '''words = ["pear", "fig", "banana"]
print(sorted(words, ___))''',
     "answer": "key=lambda w: len(w)", "out": "['fig', 'pear', 'banana']",
     "explain": "sorted 的 key 接收一个函数，用来给每个元素算排序依据；lambda w: len(w) 把单词换成它的长度，3 < 4 < 6。"},
]
