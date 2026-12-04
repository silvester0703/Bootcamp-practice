"""
在不同模式下，对象的函数不一样
读取模式下，
xx.read()  读取所有内容，返回一个str
xx.readline() 读取返回当前行，跳到下一行
xx.readlines() 读取并返回当前往后的所有行 组成的list
"""
# 读取1.txt中的内容
with open("files/1.txt",mode="r",encoding="utf-8") as f:
    str1=f.read()
    print(str1)

with open("files/1.txt",mode="r",encoding="utf-8") as f:
    print("1>"+f.readline())
    print("2>"+f.readline())

    # 移动到最开始重新读取
    f.seek(0)
    print("3>"+f.readline())