# global声明：在函数内绑定模块级变量
# 全局变量
count = 0

def increment():
    """使用global声明修改全局变量"""
    global count  # 声明count是全局变量
    count += 1

def reset_counter():
    """使用global声明重置全局计数器"""
    global count
    count = 0

# 测试代码
print(count)  # 输出: 0
increment()
increment()
print(count)  # 输出: 2
reset_counter()
print(count)  # 输出: 0

# 不使用global的情况（创建局部变量）
def create_local():
    """创建局部变量（不修改全局变量）"""
    count = 100  # 这不会修改全局count，而是创建局部变量
    print("Local count:", count)

create_local()  # 输出: Local count: 100
print(count)    # 输出: 0（全局变量未被修改）