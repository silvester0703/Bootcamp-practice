tup1 = (1, 2, 3)
print(tup1)
tup2 = 4,5,6
print(tup2,type(tup2))
tup3 = 1,
print(tup3,type(tup3))

tup4 = tuple(range(5))
print(tup4)
tup5 = tuple([1,3,5])
print(tup5)
tup6 = tuple('abc123')
print(tup6)
tup7 = list(tup6)
print(tup7)

tup8 = 1,2,3,4,5,6,7,8,9
print(tup8[::2])