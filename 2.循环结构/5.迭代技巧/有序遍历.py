#有序遍历：for x in sorted(seq): 可配 key=、reverse=
# 示例列表
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]

# 默认升序排序
print("升序排序:")
for num in sorted(numbers):
    print(num, end=" ")
print()

# 降序排序
print("\n降序排序:")
for num in sorted(numbers, reverse=True):
    print(num, end=" ")
print()

# 按绝对值排序
print("\n按绝对值排序:")
for num in sorted(numbers, key=abs):
    print(num, end=" ")
print()

# 按字符串长度排序
words = ["apple", "banana", "cherry", "date"]
print("\n按单词长度排序:")
for word in sorted(words, key=len):
    print(word, end=" ")
print()