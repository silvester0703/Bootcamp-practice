# 注释，单行注释
# 说明这段代码是做什么的、为什么要这么写。
# 让别人，甚至过一段时间后的自己，能更快看懂代码。
# 就是给代码添加说明书，不影响原来的代码的
'''
多行注释
多行注释
'''

"""
这也是多行注释
这也是多行注释
"""
print("helloworld")
print(1)
print(2,3,4)
print(5+6)
print("好好学习"+"天天详细")

# 快捷单行注释，选中多行 直接ctrl+ /
# a=1
# c=3

# -------------1、数值类型------------------
# 数值类型 int /float /complex
# 与我们数学中的数字一样，有整数、小数、复数。
# int整数 /float小数 /complex复数
# 输出int类
print(123)
# 小数float
print(3.14)
# 复数了解复数虚部 只用j表示
print(7+3j)

# -------------2、布尔类型------------------
# 布尔类型 bool
# 现实生活中表示，正反，对错的，开关的，是否，真假的等在编程都可以使用布尔类型
# 注意值就两个一个 一个是True 一个是False
# 后续比较的时候会得到布尔类型
print(True)
print(False)

# -------------3、字符串类型str------------------
# 。说白了就是一句话。由0个或者多个字符组成有限的串行的
# 可以使用单引号''英文状态的，可以使用"" 英文状态
# 还可以使用三个单引号和三个双引号 ''' '''  """ """
print('') # 空字符串
print('单引号字符串')
print("双引号字符串")

# 如果出现互相包含的情况，单引号内使用双引号，双引号内使用单引号
print("它说：'汪汪汪'")
print('它说："喵喵喵"')
# 或者内部可以使用反斜杠 \ 转义
print("他说:\"哈哈哈哈\"")
print('他说：\'嘿嘿嘿\'')

# 字符串还可以使用三引号
print('''
这也是字符串
这是三个单引号
''')

print("""
这也是字符串
这是三个单引号
""")

# 变量名 = 值
# 声明一个变量名字叫`变量名` 值是 `值`

# 声明一个变量名字叫name 值是"张三"
# 将字符串"张三"赋值给变量name
name="张三"
age =18
gender ='male'
info='大家好，我是张三'

# 没有定义变量
print('张三')
print(name)
print(name,age,gender,info)

# 列表
# ----------------1、创建列表
a = [4,5,6]
b=['a','b','c',"d"]
c=[4,5,6,'a','b','c','d',None,True,False,3.14]

# 或者有其他变量也可以直接定义在数组中
name ='张三'
age=19
gender='男'
d= [10,name,age,gender]

# ----------------2、列表维度
# 一维列表
list1=[1]
list11=[1,2,3]
# 列表中套了列表，这就是二维列表
list2=[[1],[222,44]]

# 二维列表，excel的记录，mysql一条数据都可以理解为二维结构
student=[
    ['ai1001','张三','男'],
    ['ai1002','lisi','男'],
    ['ai1003','王武','男']
]
# 三维套三层，四维套四层

# ----------------3、list多种创建形式
print("-------------3----------------")
# 直接定义
a2=[2,3,4]
# 通过字符串分割的方式，字符串有具体的规律
# split(xx) 指定xx的数据取分隔符，得到list
b2='a-b-c-d'.split('-')
print(a2)
print(b2)
# list函数，返回一个列表
# list(iter) 可迭代的，目前可迭代的有字符串和列表
c2 = list('东西南北中')
print(c2)
# ----------------4、list读取
print("---------------------4")
list3 = [1,2,3,'a','b','c',"张三丰","李思思",[50,60,70,80,90]]
print(list3)
'''
['a','z','c','y']
  0   1   2   3
  -4  -3  -2 -1  倒着读
列表都都有自己的编号，这个编号叫下标、索引。单词index，默认是从0开始的
读取语法是通过[]进行读取的例如mmlist[index]
'''
# 读取张三丰啊
print(list3[6])
print(list3[-3])

# 读取80
# 最后
print(list3[-1][-2])


# ----------------5、list区间读取
print("---------------------5")
'''
语法
mmlist[start:end:step]
表示从mmlist列表中start位置开始读取，读取到end结束(不包含)，步长为step
start end step都可以省略
mmlist[:] 从头读到尾
mmlist[start:] 表示从start读到尾
mmlist[:end] 从头读到end
mmlist[::step] 表示按照step从头读到尾
setp为负数，表示倒着读

'''
list4 = [1,2,3,'a','b','c',"张三丰","李思思",[50,60,70,80,90]]

# 读取前5个值
print(list4[:5])
# 表示对取后四个值
print(list4[-4:])
print(list4[5:])

# len(xx) 表示获取xx列表的长度
print(len(list4))

# 从0开始读，读的是到长度-1的位置，每2个读一次
# len(list4)-1 因为列表的长度是len 下标从0开始，所以最后一个数是len-1
print(list4[0:len(list4)-1:2])
print(list4[0:-1:2])
# 注意倒着读，小标start大于end
print(list4[-1:0:-2])


# --------------------------------6、list操作
print("---------------------6")
# 主要围绕着增删改查操作
# 增：append
# mmlist.append(yy) 将yy追加到mmlist中，追加到结尾
list5=['lucy','david']
list5.append("licy")
print(list5)
list5.append("喜洋洋")
list5.append("灰太狼")
print(list5)
# 增 extend
# mmlist.extend(iter),会将iter中的值一个取出依次追加到mmlist
#  iter 可迭代有str list
list5.extend('abcd')
print(list5)
list5.extend(["xx",'yyy'])
print(list5)

# 增：insert
# xxlist.insert(index,值)
# 表在xxlist的index位置插入 值
list5.insert(1,'zz')
print(list5)

# 查：index
# xxlist.index(yy)返回yy在xxlist中 第一次出现的索引位置
# 看看某个元素在xxlist的位置
loc= list5.index('喜洋洋')
print(loc)

# 改 xxlist[index]=值
# 修改xxlist的index下标的值为 值
# 下标为1替换为'李雪莹'
list5[1] = '李雪莹'
print(list5)

# 删除
# del xxlist[index] 删除xxlist index位置的值
# xxlist.pop(index) 删除 xxlist index位置的值
# xxlist.pop() 删除最后一个
# xxlist.clear()  清空所有的值 类似于mysql delete没有条件
# xxlist.remove(yy) 移除第一个 yy的值
# 删除下标为1的
del list5[1]
print(list5)
# 删除最后一个值
del list5[-1]
# 删除最后一个字
list5.pop()
print(list5)

# 找到灰太狼的位置 然后根据位置删除
index5=list5.index("灰太狼")
list5.pop(index5)
print(list5)

# 清空这个列表
list5.clear()
print(list5)


# --------------------------------7、list操作符
print("---------------------7")
# 加号 + 连接list
a3=[1,3,5]
b3=[7,9]
c3=a3+b3
print(a3)
print(b3)
print(c3)

# 星号 * 重复list
print(a3*3)

# in / not in 判断某个值是否存在/不存在list中的
# 得到的结果是布尔类型
print('aa' in a3)
print('6' not in  a3)

# + * in not in 针对str也可以使用
# str的读取方法和list一致str[index] str[start:end:step]
print("--"*10)

print('a' in "abc")
print('b' not in "abc")

'''
list还有比较常见的三个功能
xxlist.count(obj) 统计xxlist中obj出现的次数是多少
xxlist.reverse() 倒序
xxlist.sort() 排序，默认从小到大
'''
lastlist = [2,4,6,1,2,2,3,100,50]
print(lastlist.count(2)) # 2在列表中出现的次数
# 倒序,列表前后顺序对调一下
lastlist.reverse()
print(lastlist)
# 排序才是按照数值大小排序的
lastlist.sort()
print(lastlist)

# 元组
# 创建元组
tup1 = (1, 2, 3)
print(tup1)

# 元组可以省略括号
tup2 = 1, 2,3
print(tup2)

# 希望是元组，如果只有一个值的时候，逗号不能省略
tup3 = (11,)
tup4= 12,

# 可以使用tuple方法 返回元组
# tuple(iter)  iter 可迭代的，目前我们学过的有
# str/list
tup5=tuple('abcde')
print(tup5)
tup6=tuple([1,2,3])
print(tup6)

# 元组不能修改，所以没办法做正删改操作
# 但是可以查询
# 查询语法和list一样
# xxtuple[index] 读取一个值
# xxtuple[start:end:step] 区间读取
# 操作符也支持 + / * / in / not in
print("*"*50)
print(tup6[2])
print(tup6[0:2])
print(tup5*3)
print(tup5)


# 字典的定义
# 创建字典
dict1={
    "name":"zhangsan", # str作为键
    "age":22, # str类型作为键
    1:"one", # int类型作为键
    1.0:"float_one", # float类型作为键
    (1,2):"tuple"
}

print(dict1)

# 利用dict函数 通过一些二维结构来创建
"""
提供这些二维结构都可以构建字典
[[key,value],[key,value],[key,value],...]
([key,value],[key,value],[key,value],...)
[(key,value),(key,value),(key,value),...]
((key,value),(key,value),(key,value),...)
"""
list2 = [["name","张三"],["age",18],[1,2],[False,0],[True,1],[(1,2),44]]
dict2 = dict(list2)
print(dict2)

# 利用dict函数 通过dict(key=value,key=value,...)
dict3 = dict(name="灰太狼",age=2,sex="男",hobby=['被老婆打','抓羊'])
print(dict3)



# ---------------------增删改查操作开始
# --------------------- 查
"""
读取字典
xxdict[key] 读取key对应的值，如果key不存在，会报错
xxdict.get(key) 读取key对应的值，如果key不存在，返回None
xxdict.get(key,默认值)  读取key对应的值，如果key不存在，返回默认值
"""
print("-"*50+"查")
print(dict2)
# 读取name的值
print(dict2["name"])
print(dict2["age"])
print(dict2[1])
print(dict2[False])
print(dict2.get("name"))
# 读取gender的值
# print(dict2["gender"]) # 这时候报错KeyError，因为key不存在
print(dict2.get('gender')) # None
val = dict2.get('gender','保密')
print(val)

# -------------------------------- 增
"""
增
xxdict[不存在的key] =值
xxdict.update(另一个字典)
将另一个字典的值更新到xxdict，key相同的话会留下 另一个字典中的值
"""
print("-"*50+"增")
dict4 = {}
dict4["add"] =123
dict4["a"]="hhh"
dict4["b"]="heiheiei"
print(dict4)

dict5 = {'a':1,"b":2,"c":3,"d":4}
dict4.update(dict5)
print(dict4)

# -------------------------------- 改
print("-------------------------------- 改")
"""
改
xxdict[存在的key] =值
"""
dict4['c']=300
print(dict4)
# -------------------------------- 删
"""
删除
根据键删除  一对
del xxdict[key]
xxdict.pop(key)
xxdict.clear() 清空
"""
print("-------------------------------- 删")
del dict4['c']
print(dict4)

dict4.pop('a')
print(dict4)

dict4.clear()
print(dict4)

# --------------------------------操作符
"""
+ * 在dict中不支持
in、not in 智能判断键是否存在
"""
dict6 = {'a':1,"b":2,"c":3,"d":4}
print('x' in dict6)
print("x" not in dict6)

#------------------------------字典中常用的函数
"""
xxdict.keys()一次性取出所有的
xxdict.values() 一次性取出所有的值
xxdict.items() 一次行取出所有的键值对 ，但是以(key,value)形式呈现
xxdict.fromkeys(iter,value),用iter的每个值作为键，值都是value 创建一个字典
 即：创建出值一样，但是键不同的字典
"""
print(dict6.keys())
print(dict6.values())
print(dict6.items())

# dict7 = {}.fromkeys('喜洋洋与灰太狼',666)
# print(dict7)
dict_temp={} # 字典中没有内容 fromkeys 借助fromkeys生成一个字典
dict7 = dict_temp.fromkeys('喜洋洋与灰太狼',666)
print(dict7)


# -------------------------------算术运算
print("-------------------------------算术运算")
"""
四则运算
+ - * / 
幂运算
** x**y 表示x的y次方
// 整除运算，只取整数部分
% 模(余数)
"""
a=10
b=4
# c=a+b
# d=a-b
print(a+b,a-b,a*b,a/b)
# 求b的3次方
print(b**3)
# 整除
print(a//b) # 商
print(a%b)  # 余


# -------------------------------比较运算符
print("-------------------------------比较运算符")
"""
> 
<
==
>=
<=
!=
注意：==两个等号判断个值是否相同
返回的结果是bool类型，True或者False
"""
print(a>b)
print(a<b)
print(a>=b) # 大于或者等于，有一个为True，最终结果就是True
print(a<=b)
print(a==b)
print(a!=b)


# -------------------------------赋值运算符
print("-------------------------------赋值运算符")
"""
= 赋值
+=
-=
*=
/=
//=
%=
例如：
c=3 表示的是将3赋值给c
c+=4 表示的是c=c+4 
"""
c=3 #表示的是将3赋值给c
print(c)
c+=4 #表示的是c=c+4
print(c)

# 练习，两个变量 x和y ，将x和y值互换
x=100
y=200
# 方式1 ：第三个变量借助
temp = x
x=y
y=temp
print(x,y)

# 方式2：第三个变量借助
x,y = [y,x]
print(x,y)
x,y = (y,x)
print(x,y)

# 方式3：使用算术运算的方式
# 200 100
x=x+y  # x变成300
y=x-y  # y=300-100 =200
x=x-y  # x=300-200 =100
print(x,y)

# -------------------------------逻辑运算符
print("-------------------------------逻辑运算符")
"""
与    或   非
and  or    not
"""
# 逻辑运算符操作的是布尔类型的
# 可以是关系运算符的结果
# 运算规则：
# and:两边都是True，结果就是True
# or:两边都是False ，结果才是False
mm=100
print(mm>200 and mm<300)
print(mm>200 or mm<300)
print(not mm>100)

# 小练习，任意输入一个数，当成是年份
# 判断这个年份是否是闰年
# 能被4整除，且不能被100整除  或者能被400整除
num = input("请输入一个整数:") #昨天将的输入操作
year = int(num) # 将num转成整数
is_run=(year%4==0 and year%100!=0) or (year%400==0)
print(year,"是否是闰年：",is_run)


# -------------------------------成员运算符
print("-------------------------------成员运算符")

"""
in / not in
判断某个值是否在list、str、dict 
"""
# -------------------------------身份运算符
print("-------------------------------身份运算符")
"""
用来判断两个变量 是否是同一个内存地址
is , is not
a is b
等于是判断id(a)==id(b)
"""
bb=[100,200,300]
cc=bb
cc[1]=2000
print(cc)
print(bb)

#  基本类类型的值，只要数值一致，就代表内存地址一致
a=100
b=100
print(a is b)
print(id(a),id(b))

# 容器类型，直接赋值就会开辟内存空间
# c的值 开辟了一个内存空间有自己的内存地址
# d的值 开辟了一个内存空间有自己的内存地址
c=[100,200,300]
d=[100,200,300]
e=c
print(c==d,d==e) # True True
print(c is d) # False
print(c is e) # True


# 要求任意输入一个数，判断是否是偶数
# 不是的话就输出奇数

num = int(input("请输入一个数："))

# 通过两个独立的if去实现
if num % 2 == 0:
    print(num,'是偶数')

print("外面的代码1")
# 还可以继续写一个if
if num%2!=0:
    print(num,"是奇数")
print("后面的其他代码")


# 要求任意输入一个数，判断是否是偶数
# 不是的话就输出奇数

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("偶数")
else:
    print("奇数")

print('执行外面的代码')

# 随机是生成的方式，固定语法
import random
a = random.randint(1, 10) # 生成[1,10]之间的随机整数
b=random.randint(1, 10) # 生成[1,10]之间的随机整数

# 判断随机生成的数a和b的最大值
# if else 解决
if a > b:
    c=a
else:
    c=b
# 如果a大于b 最大值就是a赋值给c
# 否则的就是b赋值给c
print(a)
print(b)
print(c)

"""
三元运算符
True执行的 if 条件表达式 else False执行的
if a > b:
    c=a
else:
    c=b
"""
c = a if a>b else b
print(a,b,c)


# 随机生成0-100之间的整数
# x<60不及格 60<=x<=85 良好 x>85优秀

import random
x = random.randint(0,100) # 随机数0-100
print("x:",x)
if x<60:
    print("不及格")
elif x>=60 and x<85:
    print("良好")
else:
    print("优秀")

#如果省略else
if x<60:
    print("不及格")
elif x>=60 and x<85:
    print("良好")
elif x>=85:
    print("优秀")


# if可以嵌套，三种语法可以任意嵌套
#
# 要求输入一个数，如果在0-100之间咱们就正常优秀良好，如果不在，显示输入不合法
num2=int(input("请输入一个数："))

if num2<0 or num2>100:
    print(num2,"不在0-100之间")
else:
    if  num2<60:
        print("不及格")
    elif num2>=60 and num2<85:
        print("良好")
    else:
        print("优秀")



# 1、输出100遍hello
i=1 # 起到计数器的作用
while i<=100: # 判断条件是否真
    print("hello") # 输出
    i=i+1  # 计数器+1

# 输出1-100
# 分析输出100遍hello区别是，输出的内容变化了
# 根据上面的案例，只要将计数器输出即可
print("----"*10)
i=1
while i<=100:
    print(i)
    i=i+1

# 输出hello ，并且每次都提醒这是输出第几次hello
# 根据上面的两个案例，可以分析出，输出的内容，是计数器和hello
print("----"*10)
i=1
while i<=100:
    print(i,"次hello")
    i=i+1

# 输出，字符串拼接的操作可以有优雅的写法
# 写字符串，只要在字符串前面加f,就可以将变量放在{}里面被解析到
print("----"*10)
i=1
while i<=100:
    print(f"第{i}次hello")
    i=i+1

# 变量准备
print("----"*10)
# 变量准备
data = [
    ['张三','男',33],
    ['李四','男',44],
    ['王舞','女',22],
    ['赵柳','女',25],
    ['孙琦','女',28]
]
# 认为过年了，所有人年龄+1
# 列表的查询，列表的修改
# 获取列表长度
# data[0][-1]+=1
# data[1][-1]+=1
# data[2][-1]+=1
# ...
# 循环肚子里的代码更新，不是输出，换成了处理列表的操作
# 列表下标从0开始，如果长度是len，那么最后一个下表到len-1
i=0 # 还是计数器，但是表示的是列表的下标
while i<len(data):
    data[i][-1]+=1
    i=i+1
print(data)


i=0 # 循环变量，一直在控制循环的变化，同时它也是加入和的值
# 0和任何数相加都等于任何数
s= 0 # s用于存储每次求和的结果
while i<100:
    i+=1
    s+=i
print(i)
print(s)

# 案例
# 报数游戏：从1开始往后数到50.需要我们报的数字中不能包含3或者是3的倍数
# 汇总1-50不会淘汰的数 ，得到一个list
# 比如：
# 9 12 13 这都是不行的
# 1)不是3的倍数 循环变量%3!=0
# 2)不包含3 str(循环变量) :   "3" not in str(循环变量)
# 3)循环1-50，在循环中添加上面两个条件
n=1 # 报数，循环变量
listx=[] # list开始没有内容
while n<=50:
    if n%3!=0 and "3" not in str(n):
        # print(n) # 如果不加条件，就是输出1-50
        # 要的是list
        listx.append(n)
    n=n+1 # 循环执加1操作
print(listx)


# 遍历字符串
# 就是输出字符串中的每个字符
str1 = '字符串、元素 元组、集合 随便'
for letter in str1:
    print(letter)

print("***"*10+"遍历list")
# 遍历list和tuple
list2=['喜洋洋','灰太狼','懒羊羊','美羊羊']
for item in list2:
    print(item)

print("***"*10+"遍历 tuple")
tuple2=('喜洋洋','灰太狼','懒羊羊','美羊羊')
for item in tuple2:
    print(item)

for item in ('喜洋洋','灰太狼','懒羊羊','美羊羊'):
    print(item)

# 遍历range
print("***"*10+"遍历 range")
for num in range(5):
    print(num)

# 遍历字典
# 巩固：获取字典的值根据键进行获取的
print("***"*10+"遍历 字典")
dict_one = {"aa":10,"bb":20,"cc":30}
for key in dict_one:
    # key表示字典中每一对的键
    # dict_one[key] 这个就是根据键获取对应的值
    print(key,dict_one[key])

print(dict_one.items())
# 借助于dict_one.items()函数实现
for key,value in dict_one.items():
    print(key,value)

# 遍历集合
print("***"*10+"遍历 set")
for val in {'x','a','c',3,2,1}:
    print(val)

"""
练习：
斐波那契数列：0 1 1 2 3 5 8 13 21 34....
从第三项开始，每个值都是前两个数的和
求第22个数是多少?
1、因为从第三个数开始，第1/2两个数有了，所以
   咱们下面要循环的话就循环20个
2、后面每个数，都是前面两数相加
3、等于是加到第20个数就ok了

"""
# 使用列表存储第一个和第二个数
xxlist=[0,1]
# 后续，我们循环20次，每次都是去将倒数第一个数和倒数第二个数相加

for i in range(20):
    # num就是前两个数的和
    num = xxlist[-1]+xxlist[-2]
    # 追加到列表中
    xxlist.append(num) # [0,1,1]
    print(xxlist)
# 我要得到第最后一个数，所以-1即可
print(f"第22个数是：{xxlist[-1]}")


"""
for + for 嵌套
for + while 嵌套
while + for 嵌套
while + while 嵌套
其实可以互相转换

"""
# 分别使用while循环和for循环将每个值输出
str1 = 'xdfsafds'
# for循环
for i in str1:
    # print(i) 默认内容输出完是换行的
    # end 表示，内容输出完以后，后续你要加什么分隔符号
    # 如果不加就是默认换行\n
    # print(i,end="\n")效果一样
    print(i,end=' ')
print()# 输出的内容是空的，但是默认携带换行符号，起到换行的作用
# 通过while循环进行操作
i=0
while i<len(str1):
    print(str1[i],end=' ')
    i=i+1
print()

# 任务一
str1='abcde'
str2='xyz'
# 输出 ax ay az bx by bz cx....

# 外层循环，主要控制每次输出str1的内容
for i in str1:
    # 假设第一次拿到了a
    # 约等于第一次循环，定义了一个变量叫i="a"
    # 第一次循环就不动了
    # 当前循环就可以忽略不计了
    # a和x y z 进行拼接的话，只要循环x y z即可
    for j in str2:
        print(i+j,end=' ')
"""
for + for 嵌套
for + while 嵌套
while + for 嵌套
while + while 嵌套
其实可以互相转换

"""
# 分别使用while循环和for循环将每个值输出
str1 = 'xdfsafds'
# for循环
for i in str1:
    # print(i) 默认内容输出完是换行的
    # end 表示，内容输出完以后，后续你要加什么分隔符号
    # 如果不加就是默认换行\n
    # print(i,end="\n")效果一样
    print(i,end=' ')
print()# 输出的内容是空的，但是默认携带换行符号，起到换行的作用
# 通过while循环进行操作
i=0
while i<len(str1):
    print(str1[i],end=' ')
    i=i+1
print()

# 任务一
str1='abcde'
str2='xyz'
# 输出 ax ay az bx by bz cx....

# 外层循环，主要控制每次输出str1的内容
for i in str1:
    # 假设第一次拿到了a
    # 约等于第一次循环，定义了一个变量叫i="a"
    # 第一次循环就不动了
    # 当前循环就可以忽略不计了
    # a和x y z 进行拼接的话，只要循环x y z即可
    for j in str2:
        print(i+j,end=' ')
print()
# 1、小茗同学，第一次迟到，被罚操场跑5圈。
# 打印小名跑圈的记录
print("---"*8+"1"+"---"*8)
for i in range(5):
    print("小明跑了",i+1,"圈")

# 2、小茗同学，第2次迟到，
# 被罚操场跑5圈。
# 跑完后做了3个俯卧撑，
# 打印小明被罚记录
print("---"*8+"2"+"---"*8)
for i in range(5):
    print("小明跑了",i+1,"圈")
for i in range(3):
    print(f"小明做了{i}个俯卧撑")

# 3、小茗同学，第3次迟到，
# 被罚操场跑5圈。
# 每一圈跑完后都做了3个俯卧撑
# 打印小明被罚记录
print("---"*8+"3"+"---"*8)
for i in range(5):
    print(f"小明跑了{i+1}圈")
    # 每一圈跑完后都做了3个俯卧撑
    # 当次循环结束以后做3个
    for j in range(3):
        print(f"小明做了{j+1}个俯卧撑")

# 4、小茗同学，第4次迟到，
# 被罚操场跑5圈。
# 每一圈跑完后都做了3个俯卧撑
# 每做完1个俯卧撑再做3个蛙跳
# 打印小明被罚记录
print("---"*8+"4"+"---"*8)
for i in range(5):
    print(f"小明跑了{i+1}圈")
    for j in range(3):
        print(f"小明做了{j+1}个俯卧撑")
        for k in range(3):
            print(f"小明做了{k+1}蛙跳")
# 5、小茗同学，第5次迟到，
# 被罚操场跑5圈。
# 每跑一圈都要做俯卧撑
# 每次做的俯卧撑的个数和圈数一致
# 第一圈做1个俯卧撑 第二圈做2个俯卧撑。。
# 下标为0的是做1个俯卧撑
# 下标为1的是做2个俯卧撑
# 下标为2的是做3个俯卧撑
print("---"*8+"5"+"---"*8)
for i in range(5):
    print(f"小明跑了{i+1}圈")
    for j in range(i+1):
        print(f"小明做了{j+1}个俯卧撑")

# ---6、小茗同学，最后一次迟到，被罚操场跑5圈。
# 跑第1圈做5个俯卧撑 0 5
# 跑第2圈做4个俯卧撑 1 4
# 跑第3圈做3个俯卧撑 2 3
# 跑第4圈做2个俯卧撑 3 2
# 跑第5圈做1个俯卧撑 5 1
print("---"*8+"6"+"---"*8)
for i in range(5):
    print(f"小明跑了{i + 1}圈")
    for j in range(5-i):
        print(f"小明做了{j+1}个俯卧撑")

