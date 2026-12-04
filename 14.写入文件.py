# 就将字符串等内容写入文件中
# 导入os 内置模块 目录和文件的操作
import os
# os.path.exists(path) #判断是否存在指定的文件
# os.mkdir(path) #创建指定的文件夹
# os.mkdirs(path) #创建多层目录，比如一次性创建aa/bb/cc
# os.listdir(path) # 返回指定的目录中所有的文件的名称,以列表形式返回
# python中写路径/ 或者 \\
# print(os.path.exists(".\\xxx.py"))
# os.mkdir("aa")
# list1=os.listdir("C:\\Users\\Administrator\\Desktop\\AI10\\第02章_编程基础\\day04_\\01-授课笔记")
# print(list1)
"""
文件的写入操作
文本操作对象 =  open(file,mode='r',encoding='编码')
file：文件路径
mode：
'r'读取（默认）
'w'写入，并先截断文件
'x'排它性创建，如果文件已存在则失败
'a'打开文件用于写入，如果文件存在则在末尾追加
'b'二进制模式
't'文本模式（默认）
'+'打开用于更新（读取与写入）
'rb' 读取字节
'wb' 写入字节
'ab' 追加写入字节
encoding='编码'  常见的有 utf-8 gbk 等等
编码不对会导致乱码
"""

# files文件夹不存在就创建文件夹
if not os.path.exists('files'):
    # 创建文件夹
    os.mkdir('files')

# 往files文件夹里面的文件中写内容
file = open("files/1.txt",mode="w",encoding="utf-8")

# 调用方法写入
file.write("喜洋洋与灰太狼")
file.write("\n") # 写入换行符
file.write("猫与老鼠\n")
file.writelines(['jack','lucy\n'])

# 关闭已经打开的文件，并释放相关系统资源。
file.close()

# python处理文件有固定的结构
# 使用with的方式，内部缩进，脱离缩进的结构后，自动关闭
with open("files/1.txt",mode="w",encoding="utf-8") as f:
    f.writelines(['jack2','lucy2\n'])
