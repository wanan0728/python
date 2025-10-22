#列表：[f(x) for x in xs if cond(x)]
# 示例1：生成1-10的平方列表
squares = [x**2 for x in range(1, 11)]
print(squares)  # 输出：[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 示例2：生成1-10中偶数的平方列表
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(even_squares)  # 输出：[4, 16, 36, 64, 100]

# 示例3：将字符串列表转换为大写
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(upper_words)  # 输出：['HELLO', 'WORLD', 'PYTHON']