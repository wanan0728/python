#集合：{x for x in xs}
# 示例：使用集合推导式生成一个集合
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = {x for x in numbers}
print(unique_numbers)  # 输出: {1, 2, 3, 4, 5}