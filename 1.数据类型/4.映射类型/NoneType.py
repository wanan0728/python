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
