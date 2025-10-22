# 主动抛出：raise ValueError("msg")；重新抛出：raise
# 主动抛出异常示例
def validate_age(age):
    if age < 0:
        raise ValueError("年龄不能为负数")
    elif age < 18:
        print("未成年人")
    else:
        print("成年人")

# 测试主动抛出异常
try:
    validate_age(-5)
except ValueError as e:
    print(f"捕获到异常: {e}")

# 重新抛出异常示例
def process_data(data):
    try:
        if not data:
            raise ValueError("数据不能为空")
        # 模拟数据处理
        print(f"处理数据: {data}")
    except ValueError:
        print("在process_data中捕获到异常，重新抛出")
        raise  # 重新抛出当前异常

# 测试重新抛出异常
try:
    process_data("")
except ValueError as e:
    print(f"外层捕获到重新抛出的异常: {e}")

# 嵌套异常处理示例
def outer_function():
    try:
        inner_function()
    except ValueError as e:
        print(f"外层函数捕获到异常: {e}")

def inner_function():
    try:
        # 模拟可能出错的操作
        raise ValueError("内部函数错误")
    except ValueError:
        print("内部函数捕获到异常，重新抛出")
        raise  # 重新抛出当前异常

# 测试嵌套异常处理
outer_function()