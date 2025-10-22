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