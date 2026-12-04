# 声明变量
pi=3.14

# 声明字符串变量
ai="af10"

# 自定义函数
def my_pow(start,end,step=1,n=2):
    return [i**n for i in range(start,end)]
# 调用函数
arr1 = my_pow(1,10)
# print(arr1)
arr2 = my_pow(1,11,n=4)
# print(arr2)


