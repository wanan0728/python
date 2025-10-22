# 位置或关键字参数：def f(a, b)
def calculate_rectangle_area(length, width):
    """计算矩形面积

    参数:
        length: 长度（位置或关键字参数）
        width: 宽度（位置或关键字参数）

    返回:
        矩形的面积
    """
    return length * width

# 测试代码
# 位置参数方式调用
print(calculate_rectangle_area(5, 3))  # 输出: 15

# 关键字参数方式调用
print(calculate_rectangle_area(length=5, width=3))  # 输出: 15

# 混合方式调用
print(calculate_rectangle_area(5, width=3))  # 输出: 15