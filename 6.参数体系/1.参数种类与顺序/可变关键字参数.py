# 可变关键字参数：**kwargs（把多余的key=value实参打包为字典）
def print_user_info(**kwargs):
    """打印用户信息，接受任意数量的关键字参数

    参数:
        **kwargs: 可变数量的关键字参数（打包为字典）

    返回:
        无返回值，直接打印用户信息
    """
    print("User Information:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

def build_profile(**attributes):
    """构建用户配置文件，接受任意数量的关键字参数

    参数:
        **attributes: 可变数量的关键字参数（打包为字典）

    返回:
        包含所有属性的字典
    """
    return attributes

# 测试代码
print_user_info(name="Alice", age=25, occupation="Engineer")
# 输出:
# User Information:
# name: Alice
# age: 25
# occupation: Engineer

profile = build_profile(first_name="Bob", last_name="Smith", email="bob@example.com")
print(profile)  # 输出: {'first_name': 'Bob', 'last_name': 'Smith', 'email': 'bob@example.com'}