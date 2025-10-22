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