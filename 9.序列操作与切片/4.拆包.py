# 拆包：a, b, *rest = seq；交换：a, b = b, a
# 基本拆包示例
seq = [1, 2, 3, 4, 5]
a, b, *rest = seq
print("基本拆包:")
print("a:", a)        # 输出: 1
print("b:", b)        # 输出: 2
print("rest:", rest)  # 输出: [3, 4, 5]

# 交换变量示例
x, y = 10, 20
print("\n交换前:")
print("x:", x)  # 输出: 10
print("y:", y)  # 输出: 20
x, y = y, x
print("交换后:")
print("x:", x)  # 输出: 20
print("y:", y)  # 输出: 10

# 嵌套拆包示例
nested = [1, (2, 3), 4]
first, (second, third), fourth = nested
print("\n嵌套拆包:")
print("first:", first)    # 输出: 1
print("second:", second)  # 输出: 2
print("third:", third)   # 输出: 3
print("fourth:", fourth) # 输出: 4

# 带星号表达式拆包
numbers = range(10)
first, *middle, last = numbers
print("\n带星号表达式拆包:")
print("first:", first)      # 输出: 0
print("middle:", middle)    # 输出: [1, 2, 3, 4, 5, 6, 7, 8]
print("last:", last)        # 输出: 9

# 字符串拆包
s = "hello"
a, b, *rest = s
print("\n字符串拆包:")
print("a:", a)        # 输出: 'h'
print("b:", b)        # 输出: 'e'
print("rest:", rest)  # 输出: ['l', 'l', 'o']
