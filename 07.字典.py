# dict1 = {
#     'name':'张三',
#     'age':30,
#     2:10,
#     (10,20):['十','二十']
# }
# print(dict1,type(dict1))
#
# list1 = [['name','张三'], ['age', 30], [2, 10], [(10, 20), ['十', '二十']]]
# print(list1,type(list1))
# dict1 = dict(list1)
# print(dict1,type(dict1))
#
# dict2 = dict(name='张三',age=30,hobbies=['唱跳','rap'])
# print(dict2,type(dict2))

#
# dict1 = {'name': '张三', 'age': 30, 2: 10, (10, 20): ['十', '二十']}
# print(dict1,type(dict1))
# print(dict1['name'])
# print(dict1.get('sex','男'))
#

dict2 = {}
dict2['new'] = 123
dict2['age'] = 21
print(dict2,type(dict2))
dict3 = {'a':1, 'b':2, 'c':3,'age':['a','b','c']}
dict2.update(dict3)


dict2['c'] = 300
print(dict2)

del dict2['b']
print(dict2)
dict2.pop('c')
# print(dict2)
# dict2.clear()
print(dict2)
print(dict2.keys())
print(dict2.values())
print('new' in dict2)
print(123 in dict2.values())
