# 仅限位置参数（用/标识，3.8+）：def f(a, b, /, c)
def power(base, exponent, /, mod=None):
    """计算幂运算，前两个参数仅限位置参数

    参数:
        base: 底数（仅限位置参数）
        exponent: 指数（仅限位置参数）
        mod: 可选模数（关键字参数）

    返回:
        base^exponent 或 (base^exponent) % mod
    """
    result = base ** exponent
    if mod is not None:
        result %= mod
    return result

# 测试代码
print(power(2, 3))      # 8
print(power(2, 3, mod=5))  # 3 (8 % 5)
# print(power(base=2, exponent=3))  # 会报错，因为前两个参数不能使用关键字传参