# 条件表达式、短路：a and b、a or b常用于提供默认值。
# 示例1：使用 and 的短路特性
# 当第一个表达式为真时返回第二个表达式，否则返回第一个表达式
result = True and "Hello"
print("True and 'Hello':", result)  # 输出: Hello

result = False and "Hello"
print("False and 'Hello':", result)  # 输出: False

# 示例2：使用 or 的短路特性
# 当第一个表达式为真时返回第一个表达式，否则返回第二个表达式
default_value = "Default"
user_input = ""
result = user_input or default_value
print("空字符串 or 默认值:", result)  # 输出: Default

user_input = "User Value"
result = user_input or default_value
print("有值 or 默认值:", result)  # 输出: User Value

# 示例3：条件表达式（三元运算符）
age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {status}")

# 示例4：复杂条件表达式
x = 10
y = 20
max_value = x if x > y else y
print(f"Max between {x} and {y}: {max_value}")

# 示例5：结合使用 and 和 or 提供默认值
config = {}
port = config.get('port') or 8080
print(f"使用默认端口: {port}")

# 示例6：链式条件表达式
a, b, c = 1, 2, 3
smallest = a if a < b and a < c else (b if b < c else c)
print(f"最小值: {smallest}")