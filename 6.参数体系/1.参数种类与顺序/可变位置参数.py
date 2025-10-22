# 可变位置参数：*args（把多余的位置实参打包为元组）
def sum_numbers(*args):
    """计算任意数量数字的和

    参数:
        *args: 可变数量的位置参数（打包为元组）

    返回:
        所有输入数字的和
    """
    total = 0
    for num in args:
        total += num
    return total

def average(*numbers):
    """计算任意数量数字的平均值

    参数:
        *numbers: 可变数量的位置参数（打包为元组）

    返回:
        所有输入数字的平均值
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# 测试代码
print(sum_numbers(1, 2, 3))  # 输出: 6
print(sum_numbers(10, 20, 30, 40))  # 输出: 100

print(average(1, 2, 3, 4, 5))  # 输出: 3.0
print(average(10, 20, 30))  # 输出: 20.0