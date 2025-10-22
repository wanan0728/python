# 注解（类型提示）：def f(x: int, y: str) -> bool:（仅静态检查用，不会强制）
# bool: 布尔值
# float: 浮点数
# int: 整数
# dict: 字典
# None: 空值
def calculate_rectangle_area(length: float, width: float) -> float:
    """计算矩形面积（带类型注解）

    参数:
        length: 长度（浮点数）
        width: 宽度（浮点数）

    返回:
        矩形的面积（浮点数）
    """
    return length * width

def sum_numbers(*args: int) -> int:
    """计算任意数量整数的和（带类型注解）

    参数:
        *args: 可变数量的整数参数

    返回:
        所有输入整数的和
    """
    return sum(args)

def create_user(*, username: str, password: str, is_admin: bool = False) -> dict:
    """创建用户信息（带类型注解）

    参数:
        username: 用户名（字符串）
        password: 密码（字符串）
        is_admin: 是否是管理员（布尔值，默认False）

    返回:
        包含用户信息的字典
    """
    return {
        "username": username,
        "password": password,
        "is_admin": is_admin
    }

def print_user_info(**kwargs: str) -> None:
    """打印用户信息（带类型注解）

    参数:
        **kwargs: 可变数量的字符串参数

    返回:
        无返回值
    """
    print("User Information:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")