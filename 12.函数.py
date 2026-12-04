# 定义个函数，函数的功能就是输出1-100
# 要考虑输出几遍1-100，所以提供一个参数
def print_100(x,y):
    for j in range(x):
        for i in range(y):
            print(i,end='')
        print()
    print('打印完成',x,'次')

# 输出3遍1-100 调用函数
print_100(3,10)
# 输出13遍1-100
print_100(13,10)
# 输出43遍1-100
print_100(43,10)

# 局部变量和全局变量--------------
# 全局变量
a =10
def funA():
    print(a)
    b=20     # 局部变量
    print(b)

# 调用函数
# funA 和funA()
# funA 表示是功能体，我有这些功能,就是函数本身
# funA() 表示我要用函数的功能了
# funA()
# print(b)# 报错了

print("funb------------------")
def funB():
    a=100    # 我在函数里面将a变成了100
    print("函数内部：",a) # 输出a
funB()
print("外部",a)
# 函数内部使用了全局变量，也只是在内部变化

# 按值传递参数
def funB(x,y):
    x=x+x
    y=y+y
x=3
y=5
funB(x,y)
print(x,y)

# 按引用传递参数
def funC(list1):
    list1[0]=list1[0]**2
    list1[1]=list1[1]**2

xxlist=[3,5]
#调用函数
funC(xxlist)
print(xxlist)
# 按值赋值
a=5
b=a
print(b)
b=66
print(a)

# 按引用赋值
c=[1,2,3]
d=c
d[0]=111
print(c)

# 必备参数
def funD(x):
    # pass在没有具体功能时候，凑语法用的否则会报错
    pass

# 函数调用
# TypeError: funD() missing 1 required positional argument: 'x'
# funD()# 报错，必须要传
funD("必须给一个")
funD(None)
# 关键字参数
# 调用时，以 赋值的形式 给参数 。arg=value
# 使用关键字参数，顺序可以任意
# 如 我们写过的 print( end='') 这种写法就是关键字参数形式

print(1,2,3)
print(4,5,6,end='')
print()
# 函数的声明
def funE(name,age,gender,sal):
    print(name,age,gender,sal)

# 调用
# 默认可以按照必备参数的方式去使用
funE("张三",18,'男',66666)

# 使用关键字的形式调用，顺序可以任意
funE(name='李四',gender='保密',age=20,sal='11111')

# 同时咱们可以必备参数和关键字的形式结合使用
# 但是要注意一旦某个位置开始使用关键字，后续全部都使用关键字
funE('赵六',20,sal=300000,gender='nv')

# 默认参数
# 默认参数也叫缺省参数。调用的时候可以省略
# print("") 实际上等于print("",end="\n")
def funF(name="灰太狼",money=2):
    print(f"{name}今天的收货是{money}只羊")

# 函数调用的时候，可以没有任何参数
funF()
# 函数调用的时候,如果传参，会覆盖默认值
funF(money=200)
# # 函数调用的时候也可以传多个
funF('小灰灰',0)
funF(name='红太狼',money=0)
# 不定长参数
# 当一个函数能够处理比定义时更多参数的时候，就是不定长
# 用*args **kwargs
# args和kwargs参数名可以自定义的
def funG(*args,**kwargs):
    # args 是传入的单个值的参数，组成的元组
    print(args)
    # kwargs 传入的赋值类型的参数，key=value的形式 默认会组成字典
    print(kwargs)

funG(1,2,3)
funG(1,2,3,b=3,d=4,e=5)
funG(b=3,de=4)

# 单独*用法
# 这个单独的 * 就像一堵墙，将函数的参数分成了两部分
# 之前的它们是普通的位置参数或关键字参数
# 之后的参数（如 c, d）：它们变成了强制关键字参数（也叫命名关键字参数）。
def funX(a,b,*,c,d):
    print(a,b,c,d)
funX(1,2,c=3,d=4)
funX(1,2,d=4,c=3)
# 定义时候，还有单独的/的用法
# 注意这个而不是除法
# /左边只能按照位置传参
# /右边既可以按照普通参数一样传递，也可以按照关键字的方式传参
def funX(a,b,/,c,d):
    print(a,b,c,d)
funX(2,3,4,5)
funX(2,3,c=6,d=8)
# 调用的时候 ，*list *tuple 可以一次性传入多个值
def funZ(name,age,sex,sal):
    print(name,age,sex,sal)
student=['张三',18,'na',6666]
funZ(student[0],student[1],student[2],student[3])
#可以使用*list *tuple的方式传参，解析
# 挨个按次序取出放到参数中去
funZ(*student)

#   匿名函数 是 简单的 有返回值 的函数的变型
#   注意：复杂逻辑尽量不写匿名函数
'''
语法
lambda 参数们:返回值
'''
# 定义一个函数，传入a,b,返回他们的平方的和
def funA(a,b):
    return a**2+b**2

# 换成匿名函数的写法,函数也是可以作为参数的
lambda a,b:a**2+b**2

# 匿名函数可以直接复制给变量
funB = lambda a,b:a**2+b**2
print(funA(3,4))
print(funB(3,4))
print(funA) # 不是调用，只是函数本身
print(funB) # 也不是调用，只是函数本身

# 如果匿名函数，不起名字调用
print((lambda a,b:a**2+b**2)(3,4))

# 内置函数
# sorted(ltr)
numbers = [6,4,8,1]
rs=sorted(numbers)
print(rs)

# 针对这个进行排序
# 可以按照字符串的长度进行排序
words=["苹果","小香蕉呀","火龙果",'橘子']
# 自定义函数，表示返回字符串的长度
def get_len(str):
    return len(str)

# 应用上去以后，我们就表示的是按照字符串的长度进行排序
rs2=sorted(words,key=get_len)
print(rs2)

# 针对排序专门写了函数，太麻烦
# 匿名函数lambda表达式的方式去实现
rs3=sorted(words,key=(lambda str:len(str)))

