# 仅限关键字参数（用*分隔后面的形参）：def f(*, k1, k2)
def create_user(*, username: str, password: str, is_admin: bool = False):
    """创建用户信息，所有参数必须使用关键字传参

    参数:
        username: 用户名（仅限关键字参数）
        password: 密码（仅限关键字参数）
        is_admin: 是否是管理员，默认为False（仅限关键字参数）

    返回:
        包含用户信息的字典
    """
    return {
        "username": username,
        "password": password,
        "is_admin": is_admin
    }

# 测试代码
# 正确调用方式（必须使用关键字参数）
user1 = create_user(username="alice", password="123456")
user2 = create_user(username="bob", password="654321", is_admin=True)

print(user1)  # 输出: {'username': 'alice', 'password': '123456', 'is_admin': False}
print(user2)  # 输出: {'username': 'bob', 'password': '654321', 'is_admin': True}

# 错误调用方式（尝试使用位置参数会报错）
# create_user("alice", "123456")  # 会报错