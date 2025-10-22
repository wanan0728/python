#dict：键唯一、从3.7起保持插入顺序；操作：d[k]、get()、keys/values/items、update、字典推导式。
# 创建字典
d = {'name': 'Alice', 'age': 25, 'city': 'New York'}

# 访问元素
print(d['name'])  # Alice
print(d.get('age'))  # 25
print(d.get('country', 'USA'))  # 返回默认值USA

# 字典方法
print(d.keys())  # dict_keys(['name', 'age', 'city'])
print(d.values())  # dict_values(['Alice', 25, 'New York'])
print(d.items())  # dict_items([('name', 'Alice'), ('age', 25), ('city', 'New York')])

# 更新字典
d.update({'age': 26, 'gender': 'female'})

#“可哈希”才能做键（不可变且实现__hash__，如int/str/tuple(元素可哈希)）。
# 字典推导式示例
squares = {x: x*x for x in range(6)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 可哈希键示例
valid_keys = {
    1: 'int key',
    'hello': 'str key',
    (1, 2): 'tuple key'
}
print(valid_keys[(1, 2)])  # tuple key

# 不可哈希键示例（会报错）
try:
    invalid_key = {[1, 2]: 'list key'}
except TypeError as e:
    print(f"Error: {e}")  # Error: unhashable type: 'list'


#NoneType：只有一个实例None；用is判断
# NoneType示例
x = None
y = None

# 使用is判断None
if x is None:
    print("x is None")  # x is None

# None的比较
print(x == y)  # True
print(x is y)  # True

# None作为字典值
none_dict = {'key1': None, 'key2': 'value'}
print(none_dict)  # {'key1': None, 'key2': 'value'}


#变与不变、身份与相等
#可变：list/set/dict/bytearray；不可变：int/float/bool/str/tuple/frozenset/bytes
# 可变类型示例
mutable_list = [1, 2, 3]
mutable_set = {1, 2, 3}
mutable_dict = {'a': 1, 'b': 2}
mutable_bytearray = bytearray(b'hello')

# 修改可变对象
mutable_list.append(4)
mutable_set.add(4)
mutable_dict['c'] = 3
mutable_bytearray[0] = 72  # 'H'

print(mutable_list)  # [1, 2, 3, 4]
print(mutable_set)   # {1, 2, 3, 4}
print(mutable_dict)  # {'a': 1, 'b': 2, 'c': 3}
print(mutable_bytearray)  # bytearray(b'Hello')

# 不可变类型示例
immutable_int = 42
immutable_float = 3.14
immutable_bool = True
immutable_str = "hello"
immutable_tuple = (1, 2, 3)
immutable_frozenset = frozenset([1, 2, 3])
immutable_bytes = b'world'

# 尝试修改不可变对象会报错
try:
    immutable_str[0] = 'H'
except TypeError as e:
    print(f"Error: {e}")  # Error: 'str' object does not support item assignment

# 身份与相等比较
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True (值相等)
print(a is b)  # False (不是同一个对象)
print(a is c)  # True (是同一个对象)

#==比较值，is比较身份（同一对象）
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1  # 引用同一个对象

print("=== 列表比较 ===")
print(f"list1 == list2: {list1 == list2}")  # True - 值相等
print(f"list1 is list2: {list1 is list2}")  # False - 不同对象
print(f"list1 is list3: {list1 is list3}")  # True - 同一个对象

print(f"id(list1): {id(list1)}")
print(f"id(list2): {id(list2)}")
print(f"id(list3): {id(list3)}")


#类型检查与转换
#type(x)、isinstance(x, T)；显式转换int/float/str/list/tuple/set/dict。
# 类型检查示例
num = 42
pi = 3.14
name = "Alice"
numbers = [1, 2, 3]

print(f"type(num): {type(num)}")  # <class 'int'>
print(f"isinstance(pi, float): {isinstance(pi, float)}")  # True
print(f"isinstance(name, (str, int)): {isinstance(name, (str, int))}")  # True (str或int)

# 类型转换示例
str_num = "123"
float_str = "3.14"
list_data = (1, 2, 3)
set_data = [1, 2, 2, 3]
dict_data = [('a', 1), ('b', 2)]

print(f"int(str_num): {int(str_num)}")  # 123
print(f"float(float_str): {float(float_str)}")  # 3.14
print(f"str(num): {str(num)}")  # "42"
print(f"list(list_data): {list(list_data)}")  # [1, 2, 3]
print(f"tuple(set_data): {tuple(set_data)}")  # (1, 2, 2, 3)
print(f"set(set_data): {set(set_data)}")  # {1, 2, 3}
print(f"dict(dict_data): {dict(dict_data)}")  # {'a': 1, 'b': 2}

# 转换错误处理
try:
    invalid_int = int("abc")
except ValueError as e:
    print(f"转换错误: {e}")  # invalid literal for int() with base 10: 'abc'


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
