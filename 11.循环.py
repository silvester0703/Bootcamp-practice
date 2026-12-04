# 可迭代对象：str/list/tuple/dict/set/range

# for i in 'abc':
#     print(i)
#
# for each in range(1, 11, 2):
#     print(each)
#
# names = ['张三', '李四', '王五']
# for i in names:
#     print(i, end=' ')
# print()
#
# for i in range(len(names)):
#     print(i)
#     print(names[i])
#
# for i in range(1, 51):
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)
#
# for i in range(1, 31):
#     if i % 7 == 0 or i % 10 == 7:  # "7" in str(i)
#         print(i)
#
# sum = 0
# for i in range(1, 101):
#     sum = sum + i
# print(sum)
#
# # 斐波那契数列
# a, b = 1, 1
# print(a)
# print(b)
# for i in range(8):
#     a, b = b, a + b
#     print(b)
#
# # 用列表的方式，每次取倒数第一个和倒数第二个
# data = [1, 1]
# for i in range(8):
#     data.append(data[-1] + data[-2])
# print(data)
#
# num = 1
# for i in range(6):
#     num = 2 * (num + 1)
# print(num)
#
# t = 1
# for day in range(6, 0, -1):
#     t = (t + 1) * 2
#     print(day, t)
#     print(f'第{day}天时的桃子数量是：{t}')
#     print('第' + str(day) + '天时的桃子数量是：' + str(t))
#
# a, b, c = 3, 7, 5
# max_num = a
# if b > max_num:
#     max_num = b
# if c > max_num:
#     max_num = c
# print(max_num)
#
# a, b, c = 3, 7, 5
# max_num = (a if a > b else b) if (a if a > b else b) > c else c
# print(max_num)
#
# nums = [3, 7, 5]
# max_num = nums[0]
# for num in nums[1:]:
#     if num > max_num:
#         max_num = num
# print(max_num)
#
#
# print(max(3,7,5))


# i = 1
# while i <= 10:
#     print(i)
#     i += 1
#
# i = 1
# while i < 51:
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)
#     i += 1
#
# sum = 0
# i = 1
# while i < 101:
#     sum += i
#     i += 1
# print(sum)
#
# i = 1
# while i < 31:
#     if i % 10 == 7 or i % 7 == 0:
#         print(i)
#     i += 1
#
# t = 1
# day = 1
# while day < 7:
#     t = 2 * (t + 1)
#     day += 1
# print(f'第{day}天时的桃子数量是：{t}')


# for i in range(5):
#     for j in range(5):
#         print('*',end='')
#     print()
#
#
#
# for i in range(5):
#     for j in range(i+1):
#         print('*',end='')
#     print()
#
#
# for i in range(1,6):
#     for j in range(i):
#         print('*',end='')
#     print()
#
#
# for i in range(5,0,-1):
#     for j in range(i):
#         print('*',end='')
#     print()

# rows = 5
# for i in range(1,rows+1):
#     spaces = ' ' * (rows-i)
#     if i == 1:
#         print(spaces + '*')
#     else:
#         innner_spaces = ' ' * (2 * i - 3)
#         print(spaces + '*' + innner_spaces + '*')
#
# for i in range(rows-1,0,-1):
#     spaces = ' ' * (rows-i)
#     if i == 1:
#         print(spaces + '*')
#     else:
#         innner_spaces = ' ' * (2 * i - 3)
#         print(spaces + '*' + innner_spaces + '*')
#
#
#
# n = 4
# for i in range(-n,n+1):
#     x = abs(i)
#     spaces = ' ' * x
#     if x == n:
#         print(spaces + '*')
#     else:
#         innner_spaces = ' ' * (2 * (n-x) - 1)
#         print(spaces + '*' + innner_spaces + '*')


for i in range(1,6):
    for j in range(i):
        if i == 3:
            continue
        print('*',end='')
    print()



for i in range(1,6):
    if i == 3:
        print()
        continue
    for j in range(i):
        print('*',end='')
    print()


# [结果 for each in 可迭代对象]
# [结果 for each in 可迭代对象 if 判定条件]
# [结果1 if 判定条件 else 结果2 for each in 可迭代对象 ]

data = [1,2,3,'a','b','c',4,5,6]
nums = [i for i in data if type(i) is int]
print(nums)




print([i ** 2 if i % 2 == 0 else i ** 3 for i in range(1,6)])

tup1 = tuple(i for i in range(1,51) if i%5==0)
print(tup1)


list1 = ['张三','李四','王五']
list2 = [111,222,333]
dict = {list1[i]:list2[i] for i in range(len(list1))}
print(dict)


data = [
    ['张三',13000],
    ['李四',8888],
    ['王五',5000],
    ['赵六',15000],
    ['孙七',34333],
    ['周八',26666]
]
print([i for i in data if i[1]>12000])

nums = [1,2,2,3,4,4,4,4,3]
nuq = {x**2 for x in nums}
print(nuq)