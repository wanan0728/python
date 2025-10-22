# 函数对象一等公民：可赋值、作为参数、返回函数
def greet(name: str) -> str:
    """返回问候语"""
    return f"Hello, {name}!"

# 1. 函数可以赋值给变量
greet_func = greet
print(greet_func("Alice"))  # 输出: Hello, Alice!

# 2. 函数可以作为参数传递
def apply_func(func, value):
    """应用函数到值上"""
    return func(value)

print(apply_func(greet, "Bob"))  # 输出: Hello, Bob!

# 3. 函数可以作为返回值
def get_greeter(greeting: str):
    """返回一个问候函数"""
    def greeter(name: str):
        return f"{greeting}, {name}!"
    return greeter

morning_greet = get_greeter("Good morning")
print(morning_greet("Charlie"))  # 输出: Good morning, Charlie!

# 4. 函数可以存储在数据结构中
func_list = [greet, morning_greet]
for func in func_list:
    print(func("David"))  # 输出: Hello, David! 和 Good morning, David!

# 5. lambda表达式创建匿名函数
square = lambda x: x ** 2
print(square(5))  # 输出: 25