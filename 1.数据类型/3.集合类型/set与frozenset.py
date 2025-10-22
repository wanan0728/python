#set（可变）、frozenset（不可变）：去重与集合运算| & - ^；不保序
# 可变集合示例
s = {1, 2, 3, 2, 1}  # 自动去重
print(s)  # 输出: {1, 2, 3}

# 不可变集合示例
fs = frozenset([1, 2, 3, 2, 1])
print(fs)  # 输出: frozenset({1, 2, 3})

# 集合运算示例
a = {1, 2, 3}
b = {2, 3, 4}

print(a | b)  # 并集: {1, 2, 3, 4}
print(a & b)  # 交集: {2, 3}
print(a - b)  # 差集: {1}
print(a ^ b)  # 对称差集: {1, 4}