# a = [1,2,3]
# b = ['张三','李四','王五']
# c = [1,'abc',None,3.14,True]
# print(a)
# print(b)
# print(c)
#
# name = '赵六'
# d = [10,20,name,b]
# print(d,type(d))

# list1 = [1,2,3]
# list2 = ['123456']
# print(list2)
#
# list3 = '张三-李四-王五'.split('-')
# print(list3)
#
# data = '''
# 1
# 2
# 3
# 4
# 5
# '''
#
# result = data.split('\n')
# print(result)

#
# list1 = [1,2,'张三','李四',[5,6]]
# print(len(list1))
# print(list1[3])
# print(list1[4])
# print(list1[4][1])
# print(list1[-1][1])
#
# # range（）的参数：【起始索引，结束索引（不包含），步长（默认为1）】

#
# list1 = [1,2,'张三','李四',[5,6]]
# print(list1[0:3])
# print(list1[::-1])
# print(list1[2:4][::-1])
# print(list1[3:1:-1])
# print(list1[-2:-4:-1])
#

# list1 = ['张三','李四']
# list1.append('王五')
# print(list1)
#
# list1.extend(['赵六','孙七'])
# print(list1)
#
# list1.extend('abc')
# print(list1)
#
# list1.insert(0,'熊大')
# print(list1)
# list1.insert(list1.index('熊大')+1,'熊二')
# print(list1)
#
# list1 = ['熊大', '熊二', '张三', '李四', '王五', '赵六', '孙七', 'a', 'b', 'c']
# # del list1[5]
# del list1[list1.index('赵六')]
# print(list1)
#
# list1.pop(list1.index('熊二'))
# list1.pop()
# print(list1)
#
# list1.remove('张三')
# print(list1)
#
# del list1


a = [1,2,3]
b = [4,5,6]
print(a+b)
print(a*3)

print(3 in a)
print(5 not in b)

