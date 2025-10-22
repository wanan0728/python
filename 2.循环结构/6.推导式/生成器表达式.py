#生成器表达式（惰性）：(f(x) for x in xs)
# 示例：生成1-10的平方生成器
squares = (x**2 for x in range(1, 11))

# 使用生成器
for num in squares:
    print(num)