# 字典视图是动态的：keys()/items()随修改而变
# 创建示例字典
d = {'a': 1, 'b': 2, 'c': 3}

# 获取字典视图
keys_view = d.keys()
items_view = d.items()

print("原始字典视图:")
print("keys:", list(keys_view))    # 输出: ['a', 'b', 'c']
print("items:", list(items_view))  # 输出: [('a', 1), ('b', 2), ('c', 3)]

# 修改字典
d['d'] = 4
d['a'] = 10

print("\n修改后字典视图:")
print("keys:", list(keys_view))    # 输出: ['a', 'b', 'c', 'd']
print("items:", list(items_view))  # 输出: [('a', 10), ('b', 2), ('c', 3), ('d', 4)]

# 删除元素
del d['b']

print("\n删除后字典视图:")
print("keys:", list(keys_view))    # 输出: ['a', 'c', 'd']
print("items:", list(items_view))  # 输出: [('a', 10), ('c', 3), ('d', 4)]

