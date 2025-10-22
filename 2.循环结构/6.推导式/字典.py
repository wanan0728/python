#字典：{k: f(v) for k, v in d.items()}
# 示例：将字典中的值都乘以2
d = {'a': 1, 'b': 2, 'c': 3}
doubled_dict = {k: v*2 for k, v in d.items()}
print(doubled_dict)  # 输出: {'a': 2, 'b': 4, 'c': 6}