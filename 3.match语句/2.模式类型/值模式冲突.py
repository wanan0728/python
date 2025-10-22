#名称/值模式冲突（易错）：若想“按变量值比较”，需要限定到命名空间，如case Color.RED:或使用case _ if x == target:
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

def handle_color(color):
    match color:
        case Color.RED:  # 使用枚举限定命名空间
            print("Got RED color")  # 输出: 获得红色
        case Color.GREEN:
            print("Got GREEN color")  # 输出: 获得绿色
        case Color.BLUE:
            print("Got BLUE color")  # 输出: 获得蓝色
        case _:
            print("Unknown color")  # 输出: 未知颜色

# 测试代码
handle_color(Color.RED)  # 输出: 获得红色
handle_color(1)         # 输出: 未知颜色 (因为1不是Color枚举实例)

# 另一种方式：使用守卫条件
def handle_value(x):
    target = 42
    match x:
        case _ if x == target:  # 使用守卫条件比较值
            print("Got the target value")  # 输出: 获得目标值
        case _:
            print("Not the target value")  # 输出: 不是目标值

# 测试代码
handle_value(42)  # 输出: 获得目标值
handle_value(10)  # 输出: 不是目标值
