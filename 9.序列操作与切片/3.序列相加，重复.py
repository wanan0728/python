# 序列相加/重复：+、*；注意对嵌套可变对象的浅拷贝效应
# 示例列表
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# 序列相加示例
print("序列相加:")
combined = list1 + list2
print("list1 + list2:", combined)  # 输出: [1, 2, 3, 4, 5, 6]

# 序列重复示例
print("\n序列重复:")
repeated = list1 * 3
print("list1 * 3:", repeated)  # 输出: [1, 2, 3, 1, 2, 3, 1, 2, 3]

# 浅拷贝问题示例
print("\n浅拷贝问题:")
nested_list = [[1, 2]] * 3
print("原始嵌套列表:", nested_list)  # 输出: [[1, 2], [1, 2], [1, 2]]
nested_list[0][0] = 99
print("修改后:", nested_list)  # 输出: [[99, 2], [99, 2], [99, 2]] (所有子列表都被修改)

# 避免浅拷贝问题的方法
print("\n避免浅拷贝:")
proper_nested = [[1, 2] for _ in range(3)]
print("正确创建的嵌套列表:", proper_nested)  # 输出: [[1, 2], [1, 2], [1, 2]]
proper_nested[0][0] = 99
print("修改后:", proper_nested)  # 输出: [[99, 2], [1, 2], [1, 2]] (只有第一个子列表被修改)