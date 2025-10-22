#for循环：基于迭代协议（可迭代对象→迭代器→逐项）
# 示例1：遍历列表
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# 示例2：遍历字符串
for char in "Hello":
    print(char)

# 示例3：使用range()函数
for i in range(5):
    print(i)

# 示例4：带索引遍历
for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")

#
for i in range(5):
    print(i)
