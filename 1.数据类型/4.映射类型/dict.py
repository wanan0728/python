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
