# 索引与切片：s[i]、s[i:j:k]；负索引从尾部计数；切片不越界
# 示例字符串
s = "PythonProgramming"

# 索引示例
print("索引示例:")
print("s[0]:", s[0])       # 输出: P (第一个字符)
print("s[-1]:", s[-1])     # 输出: g (最后一个字符)
print("s[6]:", s[6])       # 输出: P (第7个字符)

# 切片示例
print("\n切片示例:")
print("s[0:6]:", s[0:6])   # 输出: Python (前6个字符)
print("s[6:]:", s[6:])     # 输出: Programming (从第7个字符到末尾)
print("s[:6]:", s[:6])     # 输出: Python (前6个字符)
print("s[-4:]:", s[-4:])   # 输出: ming (最后4个字符)
print("s[::2]:", s[::2])   # 输出: Pto rgamn (每隔一个字符)
print("s[::-1]:", s[::-1]) # 输出: gnimmargorPnohtyP (字符串反转)

# 切片不越界示例
print("\n切片不越界示例:")
print("s[0:100]:", s[0:100])   # 输出: PythonProgramming (自动截断到字符串末尾)
print("s[-100:5]:", s[-100:5]) # 输出: Pytho (自动从开头开始)

# 步长为负的切片
print("\n步长为负的切片:")
print("s[10:5:-1]:", s[10:5:-1])  # 输出: mmar (从索引10到5，反向切片)
print("s[5::-1]:", s[5::-1])      # 输出: nohtyP (从索引5到开头，反向切片)