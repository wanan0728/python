#常用内置函数
#len/abs/round/pow/divmod/sum/min/max/all/any/sorted/reversed/enumerate/zip/map/filter
# len - 返回对象长度
print(f"len('hello'): {len('hello')}")  # 5
print(f"len([1, 2, 3]): {len([1, 2, 3])}")  # 3

# abs - 返回绝对值
print(f"abs(-10): {abs(-10)}")  # 10
print(f"abs(3.14): {abs(3.14)}")  # 3.14

# round - 四舍五入
print(f"round(3.14159, 2): {round(3.14159, 2)}")  # 3.14
print(f"round(3.5): {round(3.5)}")  # 4

# pow - 幂运算
print(f"pow(2, 3): {pow(2, 3)}")  # 8
print(f"pow(2, 3, 3): {pow(2, 3, 3)}")  # 2 (2^3 % 3)

# divmod - 返回商和余数
print(f"divmod(10, 3): {divmod(10, 3)}")  # (3, 1)

# sum - 求和
print(f"sum([1, 2, 3]): {sum([1, 2, 3])}")  # 6
print(f"sum([1, 2, 3], 10): {sum([1, 2, 3], 10)}")  # 16 (初始值10)

# min/max - 最小/最大值
print(f"min([3, 1, 4]): {min([3, 1, 4])}")  # 1
print(f"max('hello'): {max('hello')}")  # 'o'

# all/any - 全真/任一为真
print(f"all([True, 1, 'a']): {all([True, 1, 'a'])}")  # True
print(f"any([False, 0, '']): {any([False, 0, ''])}")  # False

# sorted - 排序
print(f"sorted([3, 1, 2]): {sorted([3, 1, 2])}")  # [1, 2, 3]
print(f"sorted('hello', reverse=True): {sorted('hello', reverse=True)}")  # ['o', 'l', 'l', 'e', 'h']

# reversed - 反转
print(f"list(reversed([1, 2, 3])): {list(reversed([1, 2, 3]))}")  # [3, 2, 1]

# enumerate - 枚举
print(f"list(enumerate(['a', 'b'])): {list(enumerate(['a', 'b']))}")  # [(0, 'a'), (1, 'b')]

# zip - 并行迭代
names = ['Alice', 'Bob']
ages = [25, 30]
print(f"list(zip(names, ages)): {list(zip(names, ages))}")  # [('Alice', 25), ('Bob', 30)]

# map - 映射
print(f"list(map(str.upper, ['a', 'b'])): {list(map(str.upper, ['a', 'b']))}")  # ['A', 'B']

# filter - 过滤
print(f"list(filter(lambda x: x > 0, [-1, 0, 1])): {list(filter(lambda x: x > 0, [-1, 0, 1]))}")  # [1]