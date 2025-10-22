#str（不可变）：Unicode 文本；切片、拼接、len()、成员运算in；常用方法：split/join/replace/strip/find
# 字符串示例
s = "Hello, World!"

# 切片操作
print(s[0:5])  # 输出: Hello

# 拼接操作
s2 = " Python"
print(s + s2)  # 输出: Hello, World! Python

# len()函数
print(len(s))  # 输出: 13

# 成员运算in
print("World" in s)  # 输出: True

# split方法
print(s.split(","))  # 输出: ['Hello', ' World!']

# join方法
words = ["Hello", "World"]
print(" ".join(words))  # 输出: Hello World

# replace方法
print(s.replace("World", "Python"))  # 输出: Hello, Python!

# strip方法
s3 = "   Hello   "
print(s3.strip())  # 输出: Hello

# find方法
print(s.find("World"))  # 输出: 7


#格式化：f"{name=}"、"{:.2f}".format(x)、"%d" % n。推荐f-string。
# 格式化示例
name = "Alice"
x = 3.1415926
n = 42

# f-string 格式化
print(f"{name=}")  # 输出: name='Alice'
print(f"Value: {x:.2f}")  # 输出: Value: 3.14

# format方法格式化
print("Value: {:.2f}".format(x))  # 输出: Value: 3.14

# %格式化
print("Number: %d" % n)  # 输出: Number: 42


#转义与原始字符串：r"\n"不转义
# 转义字符示例
print("Hello\nWorld")  # 输出: Hello
                       # World (换行)

# 原始字符串示例
print(r"Hello\nWorld")  # 输出: Hello\nWorld (不转义)

# 其他转义字符示例
print("Tab:\tHello")  # 输出: Tab:    Hello
print("Backslash: \\")  # 输出: Backslash: \
print("Double quote: \"")  # 输出: Double quote: "
print("Single quote: \'")  # 输出: Single quote: '


#bytes（不可变）与bytearray（可变）：二进制数据；编码解码：s.encode('utf-8')、b.decode('utf-8')。
# bytes示例
b = b"Hello"  # 创建bytes对象
print(b)  # 输出: b'Hello'
print(type(b))  # 输出: <class 'bytes'>

# bytearray示例
ba = bytearray(b"Hello")  # 创建bytearray对象
print(ba)  # 输出: bytearray(b'Hello')
print(type(ba))  # 输出: <class 'bytearray'>

# 编码示例
s = "你好"
encoded = s.encode('utf-8')  # 字符串编码为bytes
print(encoded)  # 输出: b'\xe4\xbd\xa0\xe5\xa5\xbd'

# 解码示例
decoded = encoded.decode('utf-8')  # bytes解码为字符串
print(decoded)  # 输出: 你好

# bytearray可变操作
ba[0] = 65  # 修改第一个字节为ASCII码65('A')
print(ba)  # 输出: bytearray(b'Aello')


#list（可变）：append/extend/insert/pop/remove/clear/reverse/sort；切片赋值可批量改动
# list示例
lst = [1, 2, 3, 4, 5]

# append方法 - 在列表末尾添加元素
lst.append(6)
print(lst)  # 输出: [1, 2, 3, 4, 5, 6]

# extend方法 - 扩展列表
lst.extend([7, 8])
print(lst)  # 输出: [1, 2, 3, 4, 5, 6, 7, 8]

# insert方法 - 在指定位置插入元素
lst.insert(0, 0)
print(lst)  # 输出: [0, 1, 2, 3, 4, 5, 6, 7, 8]

# pop方法 - 移除并返回指定位置元素
popped = lst.pop()
print(popped)  # 输出: 8
print(lst)  # 输出: [0, 1, 2, 3, 4, 5, 6, 7]

# remove方法 - 移除第一个匹配的元素
lst.remove(0)
print(lst)  # 输出: [1, 2, 3, 4, 5, 6, 7]

# clear方法 - 清空列表
lst.clear()
print(lst)  # 输出: []

# 重新初始化列表
lst = [3, 1, 4, 2, 5]

# reverse方法 - 反转列表
lst.reverse()
print(lst)  # 输出: [5, 2, 4, 1, 3]

# sort方法 - 排序列表
lst.sort()
print(lst)  # 输出: [1, 2, 3, 4, 5]

# 切片赋值批量修改
lst[1:3] = [20, 30]
print(lst)  # 输出: [1, 20, 30, 4, 5]


#tuple（不可变）：可用于多值返回与拆包；单元素要写(1,)
# tuple示例
# 创建元组
t = (1, 2, 3, 4, 5)
print(t)  # 输出: (1, 2, 3, 4, 5)

# 单元素元组
single = (1,)
print(single)  # 输出: (1,)

# 多值返回
def get_values():
    return 1, 2, 3  # 实际上是返回一个元组

result = get_values()
print(result)  # 输出: (1, 2, 3)

# 拆包
a, b, c = get_values()
print(a, b, c)  # 输出: 1 2 3

# 元组不可变性示例
try:
    t[0] = 10  # 尝试修改元组
except TypeError as e:
    print(e)  # 输出: 'tuple' object does not support item assignment

# 元组切片
print(t[1:3])  # 输出: (2, 3)

# 元组拼接
t2 = (6, 7)
print(t + t2)  # 输出: (1, 2, 3, 4, 5, 6, 7)

# 元组长度
print(len(t))  # 输出: 5

# 成员运算
print(3 in t)  # 输出: True


#range：惰性序列，range(start, stop, step)
# range示例
# 创建range对象
r = range(5)  # 0到4
print(list(r))  # 输出: [0, 1, 2, 3, 4]

# 指定起始和结束
r = range(1, 6)  # 1到5
print(list(r))  # 输出: [1, 2, 3, 4, 5]

# 指定步长
r = range(0, 10, 2)  # 0, 2, 4, 6, 8
print(list(r))  # 输出: [0, 2, 4, 6, 8]

# 负步长
r = range(5, 0, -1)  # 5到1
print(list(r))  # 输出: [5, 4, 3, 2, 1]

# range切片
r = range(10)[2:6]
print(list(r))  # 输出: [2, 3, 4, 5]

# range长度
print(len(range(5)))  # 输出: 5

# 成员运算
print(3 in range(5))  # 输出: True
print(5 in range(5))  # 输出: False

# range不可变性
try:
    range(5)[0] = 10  # 尝试修改range
except TypeError as e:
    print(e)  # 输出: 'range' object does not support item assignment

# range迭代
for i in range(3):
    print(i, end=" ")  # 输出: 0 1 2
print()

# range与list转换
numbers = list(range(1, 6))
print(numbers)  # 输出: [1, 2, 3, 4, 5]



