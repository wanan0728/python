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