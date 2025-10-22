# 类模式（配合__match_args__或数据类@dataclass）
# @dataclass
# class Point: x: int; y: int
#
# match p:
#     case Point(0, y): ...
#     case Point(x=x, y=y) if x > 0: ...   # 守卫（guard）

from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

def handle_point(p):
    match p:
        case Point(0, y):  # 匹配x=0的点
            print(f"点在Y轴上，y坐标为: {y}")
        case Point(x=x, y=y) if x > 0:  # 匹配x>0的点，带守卫条件
            print(f"点在X轴右侧，坐标为: ({x}, {y})")
        case _:
            print("其他位置的点")

# 示例用法
p1 = Point(0, 5)
p2 = Point(2, 3)
p3 = Point(-1, 4)

handle_point(p1)  # 输出: 点在Y轴上，y坐标为: 5
handle_point(p2)  # 输出: 点在X轴右侧，坐标为: (2, 3)
handle_point(p3)  # 输出: 其他位置的点

