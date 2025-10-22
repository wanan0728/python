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