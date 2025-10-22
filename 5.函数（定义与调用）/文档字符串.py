# 文档字符串：首行三引号写用途与参数，help(func)可见
def calculate_circle_area(radius: float) -> float:
    """计算圆的面积

    参数:
        radius: 圆的半径

    返回:
        圆的面积
    """
    return 3.14159 * radius ** 2

def is_prime(number: int) -> bool:
    """检查数字是否为质数

    参数:
        number: 要检查的数字

    返回:
        如果是质数返回True，否则返回False
    """
    if number <= 1:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

def greet_user(name: str, greeting: str = "Hello") -> str:
    """生成用户问候语

    参数:
        name: 用户名
        greeting: 问候语，默认为"Hello"

    返回:
        包含问候语和用户名的字符串
    """
    return f"{greeting}, {name}!"

# 测试代码
print(calculate_circle_area(5.0))  # 输出: 78.53975
print(is_prime(7))  # 输出: True
print(greet_user("Alice"))  # 输出: Hello, Alice!
print(greet_user("Bob", "Hi"))  # 输出: Hi, Bob!