# 算术运算符
# x ** y 表示 x 的 y 次幂
# x // y 表示 整除 只得到整数部分
# x % y 表示取余数（模运算）
from hashlib import algorithms_available

# a,b = 8,20
# print(a,b)
# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a ** 2)
# print(16 ** 0.5)
# print(16 **(1/2))
# print(8 **(1/3))
# print(b // a)
# print(b % a)

# 比较运算符
# > <  <=  >=  === !=\
# print(a == b)
# print( 5 < a < 10 < b < 25)

 # 赋值运算符
 # = += -= *= /= **= //=

# a = 10
# b = 10
# print(id(a))
# print(id(b))
#
# x = 1
# y = 2
# print(x , y)
#
# z = x
# x = y
# y = z
# print(x , y)
#
# x,y = y,x
# print(x , y)
#
# c = 1
# c += 5
# print(c)

# 逻辑运算符

year = 2000
result = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(result)

list1 = [1,3,5,7]
list2 = [1,3,5,7]
print(list1 is list2)
list3 = list2
print(list3 is list2)
print(list3)
list3[0] = 1000
print(list3)
print(list2)

list4 = list2.copy()
print(list4 )
list4[-1] = 999
print(list4)
print(list2)

list5 = list2[:]
print(list5)
print(list5 is list2)


a =[1,[2,3]]
b = a.copy()
print(b)
b[1][0] = 99
print(b)
print(a)
print('=' * 20)


import copy

aa = [1,[2,3]]
bb = copy.deepcopy(aa)
print(bb)
bb[1][0] = 99
print(bb)
print(aa)

a = [1,2,3]
b = [1,2,3]
print(a == b)
print(a is b)

a=[1,2,3]
b=a
print(a == b)
print(a is b)

