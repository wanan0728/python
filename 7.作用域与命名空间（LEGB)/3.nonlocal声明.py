# nonlocal声明：在内层函数绑定外层（非全局）变量
def outer_function():
    # 外层函数变量
    outer_var = "outer variable"

    def inner_function():
        # 使用nonlocal声明修改外层函数变量
        nonlocal outer_var
        outer_var = "modified outer variable"
        print("Inner function:", outer_var)

    print("Before inner function:", outer_var)  # 输出: Before inner function: outer variable
    inner_function()  # 输出: Inner function: modified outer variable
    print("After inner function:", outer_var)   # 输出: After inner function: modified outer variable

# 测试函数
outer_function()