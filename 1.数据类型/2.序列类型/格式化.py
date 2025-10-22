#格式化：f"{name=}"、"{:.2f}".format(x)、"%d" % n。推荐f-string。
# 格式化示例
name = "Alice"
x = 3.1415926
n = 42

# f-string 格式化
print(f"{name=}")  # 输出: name='Alice'
print(f"Value: {x:.2f}")  # 输出: Value: 3.14

# format方法格式化
print("Value: {:.2f}".format(x))  # 输出: Value: 3.14

# %格式化
print("Number: %d" % n)  # 输出: Number: 42