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