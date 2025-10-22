# 查找顺序：Local → Enclosing（嵌套）→ Global → Builtins
# 全局变量
global_var = "global variable"

def outer_function():
    # 嵌套作用域变量
    enclosing_var = "enclosing variable"

    def inner_function():
        # 局部变量
        local_var = "local variable"

        # 1. 查找局部变量
        print(local_var)  # 输出: local variable

        # 2. 查找嵌套作用域变量
        print(enclosing_var)  # 输出: enclosing variable

        # 3. 查找全局变量
        print(global_var)  # 输出: global variable

        # 4. 查找内置作用域
        print(len([1, 2, 3]))  # 输出: 3 (使用内置函数len)

    inner_function()

# 测试函数
outer_function()