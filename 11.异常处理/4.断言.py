# 断言：assert cond, "message"（仅调试用途）
# 示例1：基本断言用法
def calculate_discount(price, discount):
    assert price > 0, "价格必须大于0"
    assert 0 <= discount <= 1, "折扣必须在0到1之间"
    return price * (1 - discount)

# 测试示例1
print("测试calculate_discount函数:")
print(calculate_discount(100, 0.2))  # 正常情况
try:
    print(calculate_discount(-50, 0.1))  # 触发断言: 价格必须大于0
except AssertionError as e:
    print(f"捕获到断言错误: {e}")

try:
    print(calculate_discount(100, 1.5))  # 触发断言: 折扣必须在0到1之间
except AssertionError as e:
    print(f"捕获到断言错误: {e}")

# 示例2：输入验证
def process_age(age):
    assert isinstance(age, int), "年龄必须是整数"
    assert age >= 0, "年龄不能为负数"
    print(f"处理年龄: {age}")

# 测试示例2
print("\n测试process_age函数:")
process_age(25)  # 正常情况
try:
    process_age(-5)  # 触发断言: 年龄不能为负数
except AssertionError as e:
    print(f"捕获到断言错误: {e}")

try:
    process_age("25")  # 触发断言: 年龄必须是整数
except AssertionError as e:
    print(f"捕获到断言错误: {e}")

# 示例3：调试复杂条件
def divide_numbers(a, b):
    assert b != 0, "除数不能为零"
    assert isinstance(a, (int, float)), "被除数必须是数字"
    assert isinstance(b, (int, float)), "除数必须是数字"
    return a / b

# 测试示例3
print("\n测试divide_numbers函数:")
print(divide_numbers(10, 2))  # 正常情况
try:
    print(divide_numbers(10, 0))  # 触发断言: 除数不能为零
except AssertionError as e:
    print(f"捕获到断言错误: {e}")

try:
    print(divide_numbers("10", 2))  # 触发断言: 被除数必须是数字
except AssertionError as e:
    print(f"捕获到断言错误: {e}")