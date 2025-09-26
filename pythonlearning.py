# -*- compile-command: "python pythonlearning.py"; -*-
"""
我是多行注释
"""

print(
    "哈哈哈", "嘿嘿嘿"
)  # print（）中有引号，即打印引号中的内容；无引号则会被识别为变量名，并打印变量的值
# 输出多个值或多句话时，要用逗号隔开
print("哈哈哈嘿嘿嘿")
print("哈哈哈", "嘿嘿嘿", sep=",")
print("哈哈哈", "嘿嘿嘿", sep="/")
# sep用来间隔多个值
print("hhh", end=",")
print("mamba")
# end用来设定结尾（默认是换行）
num1 = 3
num2 = 10
total = num1 + num2
print(num1, end="/")
print(total)
# 变量名 = 值
a = 6
print(a, end=",")
a = "老大"
print(a)
# 同一个变量可以被反复赋值（覆盖），但python是从上到下运算
# 标识符：程序员定义的变量名、函数名.  1:只可由字母、数字、下划线组成. 2:不可以以数字开头. 3:不能为关键字（python中已使用的标识符）4:严格区分大小写
num = 1
print(type(num))
# 数据类型：1.整数int 2.浮点型float 3.布尔型bool(通常用于判断。布尔值可以当作整数来对待。True相当于1，False相当于0.) 4.复数complex(固定写法：z = a + bj)
# 用type检测数据类型
ma = 2 + 2j
ma2 = 1 + 1j
print(ma + ma2)  # 复数

# 字符串(str):需要加上引号，单引号双引号都可以。多行用三引号
# name = mb 报错，mb作为字符串没有打引号，被识别为变量名(mb没有被赋值)

# 占位符：生成一定格式的字符串(占位符只是占位置不会输出)   占位符的三种方式：1.% 2.format（）3.格式化f

# %s 字符串
name = "mamba"
print("我的名字:%s" % name)
# %d 整数
age = 18
print("我的名字：%s,年龄:%d" % (name, age))
# %4d 有位数的整数(数字设置位数，不足前面补空白)
a = 123
print("%4d" % a)  # 位数不足则前面用空格补全，位数超过原样输出
print("%04d" % a)  # 位数不足则用0在前面补全
print("%02d" % a)  # 超过则原样输出
# %f 浮点数（默认小数点后六位,遵循四舍五入）
# %4f 同理
a = 1.2
print("%f" % a)
# %%
print("我是%%的1%%" % ())

# f格式化  书写方式：f"{表达式}"
print(f"我的名字是{name},我今年{age}岁")

# 运算符：1.算数运算符 2.赋值运算符 3.比较运算符 4.逻辑运算符 5.三目运算（三元表达式）
# 1.算数运算符 + - * / // % ** 加 减 乘 除 商取整数部分 整除取余数 幂
print(age / a)  # 除法结果是浮点数
a = 5
b = 2
print(a // b)
print(a % b)
print(7 // 2)
print(7.0 // 2)  # 使用算数运算符，若式子中有浮点数，则结果必是浮点数
# 2.赋值运算符 =  +=  -=  *=  /=  %=  **=  //=
"""
a += 1 等效于 a = a + 1

"""
# 3.比较运算符 == != > < >= <=
# 4.逻辑运算符 and or not
a = "哈哈"
b = "嘻嘻"
if a == "哈哈" and b == "嘻嘻":
    print("a and b are both laughing")

fruit = "apple"
if fruit == "apple" or fruit == "banana":
    print("my roommate took some fruit")

print(3 > 9)
print(not 3 > 9)
# 三目运算符 if-else if-elif if-elif-else
# 1. if-else
"""
a = 8
b = 5
if a <= b:
    print("a小于等于b")
else:
    print("a大于b")
等价于下面👇
print('a小于等于b') if a<= b else print('a大于b')
"""
# 2. if-elif 以及if-elif-else
score = 1991
if 85 <= score <= 100:
    print("牛逼")
elif 60 <= score < 85:
    print("还行")
elif 0 <= score < 60:
    print("菜逼")
else:
    print("分数无效")

# input() 输入函数
# input(prompt) prompt是提示，会在控制台中提示
# input("请输入：") #这种交互式的命令不能用spc c c，要在emacs终端去执行

# 转义字符 \t 制表符 通常表示空四个字符，也称缩进
print("姓名\t年龄\t电话")
# 转义字符 \n 换行符
print("嘻嘻\n不嘻嘻")
# 转义字符 \r 回车 将当前位置移到本行开头
print("mamba\rout")
# 转义字符 \\
print(
    "sixs\\tar"
)  # 如果不打\\则斜杠和后面的t会被识别为制表符，所以打双斜杠以代表只是为了输出一个斜杠
# 转义字符 r 取消转义
print(r"sixs\\tar")  # r 放在引号前


# if 判断
age = 17
if age < 18:
    print("未成年人禁止上网")
age = 21
if age < 18:
    print("未成年人禁止上网")

"""
score = input('请输入成绩')
if score =='100':
  print('有了兄弟有了')
if score =='59':
  print('捞不起来了沉底了')
"""
# if 嵌套
ticket = True
temp = 38.5
if ticket == True:
    print("可以进站--->", end="")
    if 36.3 <= temp < 37.2:
        print("体温正常")
    else:
        print("隔离")
else:
    print("无法进站")
