#list（可变）：append/extend/insert/pop/remove/clear/reverse/sort；切片赋值可批量改动
# list示例
lst = [1, 2, 3, 4, 5]

# append方法 - 在列表末尾添加元素
lst.append(6)
print(lst)  # 输出: [1, 2, 3, 4, 5, 6]

# extend方法 - 扩展列表
lst.extend([7, 8])
print(lst)  # 输出: [1, 2, 3, 4, 5, 6, 7, 8]

# insert方法 - 在指定位置插入元素
lst.insert(0, 0)
print(lst)  # 输出: [0, 1, 2, 3, 4, 5, 6, 7, 8]

# pop方法 - 移除并返回指定位置元素
popped = lst.pop()
print(popped)  # 输出: 8
print(lst)  # 输出: [0, 1, 2, 3, 4, 5, 6, 7]

# remove方法 - 移除第一个匹配的元素
lst.remove(0)
print(lst)  # 输出: [1, 2, 3, 4, 5, 6, 7]

# clear方法 - 清空列表
lst.clear()
print(lst)  # 输出: []

# 重新初始化列表
lst = [3, 1, 4, 2, 5]

# reverse方法 - 反转列表
lst.reverse()
print(lst)  # 输出: [5, 2, 4, 1, 3]

# sort方法 - 排序列表
lst.sort()
print(lst)  # 输出: [1, 2, 3, 4, 5]

# 切片赋值批量修改
lst[1:3] = [20, 30]
print(lst)  # 输出: [1, 20, 30, 4, 5]