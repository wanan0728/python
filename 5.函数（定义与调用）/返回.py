# 返回：return可返回多个值（实为元组打包/拆包）
def get_user_info(user_id: int) -> tuple:
    """获取用户信息并返回多个值（元组打包）

    参数:
        user_id: 用户ID

    返回:
        元组包含用户名(str), 年龄(int), 是否活跃(bool)
    """
    # 模拟数据库查询
    if user_id == 1:
        return ("Alice", 25, True)
    elif user_id == 2:
        return ("Bob", 30, False)
    else:
        return ("Guest", 0, False)

def calculate_stats(numbers: list) -> tuple:
    """计算列表的统计信息

    参数:
        numbers: 数字列表

    返回:
        元组包含(最小值, 最大值, 平均值)
    """
    if not numbers:
        return (0, 0, 0)
    return (min(numbers), max(numbers), sum(numbers)/len(numbers))

# 测试代码
# 元组拆包接收多个返回值
name, age, is_active = get_user_info(1)
print(f"用户: {name}, 年龄: {age}, 活跃: {is_active}")  # 用户: Alice, 年龄: 25, 活跃: True

min_val, max_val, avg = calculate_stats([1, 2, 3, 4, 5])
print(f"最小值: {min_val}, 最大值: {max_val}, 平均值: {avg}")  # 最小值: 1, 最大值: 5, 平均值: 3.0

# 也可以直接接收元组
user_info = get_user_info(2)
print(f"用户信息元组: {user_info}")  # 用户信息元组: ('Bob', 30, False)