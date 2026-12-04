"""
推导式
一般用于逻辑不复杂的处理
把他当成简单的for循环的变型，复杂的逻辑我们不使用推导式
语法：
xx=[对变量的处理 for 变量 in iter]
xx=[判断处理 for 变量 in iter if 表达式]
"""
# 案例1 创建一个list 列表中的值range(1,11),每个值的平方
# c
list1=[]
for i in range(1,11): # 遍历1-10
    list1.append(i**2) # 每个值的平方追加到list1中去
print(list1) # 输出

# (2)选择推导式的方式 列表的推导式
# 推导式本质就是上面的传统方式的另一个写法
list2=[j**2 for j in range(1,11)]
print(list2)

# 案例2  创建一个list 列表中的值range(1,11) 偶数的平方
# 第一个使用传统list + append
list3=[]
for i in range(1,11):
    if i%2==0:
        list3.append(i**2)
print(list3)

# 第二使用推导式的方式
list4=[i**2 for i in range(1,11) if i%2==0]
print(list4)

# 案例3  创建一个list 列表中的值range(1,11) 偶数的平方 奇数的立方
# 第一个使用传统list + append
list5=[]
for i in range(1,11):
    if i%2==0:
        list5.append(i**2)
    else:
        list5.append(i**3)
print(list5)
# 推导式
list6=[i**2 if i%2==0 else i**3 for i in range(1,11)]
print(list6)

# 内置函数bin()
# 获取一个数的二进制的数值
# 日常生活中是10进制，所以9之后 是10表示🔟
# 举例子     8进制， 所以7之后 是10 表示8
#           2进制， 所以1之后 是10 表示2
print(bin(1)) # 0b1
print(bin(2)) # 0b10
print(bin(3)) # 0b11

# 创建一个字典，要求建是1-10 ，值是1-10的二进制
dict1={}
for i in range(1,11):
    dict1[i] = bin(i)[2:]
print(dict1)

# 推导式
dict2={i:bin(i)[2:] for i in range(1,11)}
print(dict2)


# 模块也可以说是库(包)
# 1、导入模块名[文件名，不需要加py]
# 这时候模块就变成了对象【面向对象内容之后比较容易理解】
# 现阶段，记住一点：对象中的内容访问使用点.访问即可
import mytools
# 模块中的内容需要通过mytools.去使用
mypi=mytools.pi
print(mypi)

# 可以使用函数
# 调用函数
rs=mytools.my_pow(3,8)
print(rs)

# 可以通过from 从文件中 导入部分内容import
# 表示当前文件中有一个函数叫my_pow
from mytools import my_pow

# 使用的时候，就不需要mytools.了，
# 只要直接使用函数名即可
rs2=my_pow(3,8)
print(rs2)

# * 表示将所有的函数和变量都导入
from mytools import *
rs3=my_pow(3,8)
print(rs3)
print(pi)
print(ai)

# 导入之后也可以进行重命名
# 将导入的模块mytools 重新命名为tool
import mytools as tool
# 后续通过tool直接使用
print(tool.arr1)

# 咱们使用过模块
import random
import sys

# 模块查找的过程
# 1、在当前目录中找有没有叫 你导入的文件名.py文件
#     例如，我导入的是叫mytools 那么他就来当前文件夹找有没有叫mytools.py
# 2、在内置模块中找有没有
# 3、会从安装的第三方库中查找


