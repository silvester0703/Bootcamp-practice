# set1 = {'张三','李四','王五'}
# print(set1,type(set1))
#
# set1.add('赵六')
# print(set1,type(set1))
#
# set1.update(['孙七','周八'])
# print(set1,type(set1))
#
# set1.remove('周八')
# print(set1,type(set1))
# set1.discard('周八')
# print(set1)
#
# print(111 in set1)

set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
print(set1 & set2)
print(set1 | set2)
print(set1 - set2)
print(set1 ^ set2)

print(list(set([1,1,2,2,3,4])))