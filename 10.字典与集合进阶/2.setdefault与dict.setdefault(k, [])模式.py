# setdefault与dict.setdefault(k, [])模式；collections.defaultdict(list)更优
# 示例字典
data = {}

# 使用setdefault方法
print("使用setdefault方法:")
# 当键不存在时，设置默认值并返回
value = data.setdefault('key1', [])
value.append(1)
print("data:", data)  # 输出: {'key1': [1]}

# 当键存在时，直接返回值
value = data.setdefault('key1', [])
value.append(2)
print("data:", data)  # 输出: {'key1': [1, 2]}

# 使用collections.defaultdict
from collections import defaultdict

print("\n使用collections.defaultdict:")
dd = defaultdict(list)
dd['key2'].append(1)
dd['key2'].append(2)
print("defaultdict:", dd)  # 输出: defaultdict(<class 'list'>, {'key2': [1, 2]})

# 比较两种方式
print("\n比较两种方式:")
# 传统方式
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
word_counts = {}
for word in words:
    word_counts.setdefault(word, 0)
    word_counts[word] += 1
print("传统方式计数:", word_counts)  # 输出: {'apple': 3, 'banana': 2, 'cherry': 1}

# defaultdict方式
dd_counts = defaultdict(int)
for word in words:
    dd_counts[word] += 1
print("defaultdict计数:", dd_counts)  # 输出: defaultdict(<class 'int'>, {'apple': 3, 'banana': 2, 'cherry': 1})