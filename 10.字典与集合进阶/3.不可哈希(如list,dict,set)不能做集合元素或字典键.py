# 不可哈希（如list/dict/set）不能做集合元素或字典键。必要时转成tuple/frozenset
# 示例1：尝试使用列表作为字典键（会报错）
try:
    d = {[1, 2]: "value"}  # TypeError: unhashable type: 'list'
except TypeError as e:
    print("错误示例1:", e)

# 示例2：尝试使用集合作为集合元素（会报错）
try:
    s = {{1, 2}}  # TypeError: unhashable type: 'set'
except TypeError as e:
    print("错误示例2:", e)

# 正确解决方案1：将列表转换为元组作为字典键
list_data = [1, 2, 3]
d = {tuple(list_data): "value"}
print("\n使用元组作为字典键:", d)  # 输出: {(1, 2, 3): 'value'}

# 正确解决方案2：将集合转换为frozenset作为集合元素
set_data = {1, 2, 3}
s = {frozenset(set_data)}
print("使用frozenset作为集合元素:", s)  # 输出: {frozenset({1, 2, 3})}

# 示例3：嵌套结构的处理
nested_data = {'a': [1, 2], 'b': [3, 4]}
# 将字典的值(列表)转换为元组
frozen_dict = {k: tuple(v) for k, v in nested_data.items()}
print("\n嵌套结构处理:", frozen_dict)  # 输出: {'a': (1, 2), 'b': (3, 4)}

# 示例4：复杂结构的哈希化
complex_data = {'key': [{'a': 1}, {'b': 2}]}
# 将内部字典转换为frozenset的元组
hashable_data = {
    'key': tuple(frozenset(d.items()) for d in complex_data['key'])
}
print("复杂结构哈希化:", hashable_data)  # 输出: {'key': (frozenset({('a', 1)}), frozenset({('b', 2)}))}