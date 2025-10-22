# 定义：def name(params) -> return_type:（返回注解可选）
def greet(name: str) -> str:
    """返回问候语"""
    return f"Hello, {name}!"

def calculate_area(length: float, width: float) -> float:
    """计算矩形面积"""
    return length * width

def is_even(number: int) -> bool:
    """检查数字是否为偶数"""
    return number % 2 == 0

# 测试代码
print(greet("Alice"))  # 输出: Hello, Alice!
print(calculate_area(5.0, 3.0))  # 输出: 15.0
print(is_even(4))  # 输出: True
print(is_even(7))  # 输出: False