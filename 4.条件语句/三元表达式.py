# 三元表达式：a if cond else b
def check_even_odd(x):
    return "偶数" if x % 2 == 0 else "奇数"

# 测试代码
print(check_even_odd(4))  # 输出: 偶数
print(check_even_odd(7))  # 输出: 奇数