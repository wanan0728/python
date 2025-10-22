# 生成器函数：含yield；yield from委托子迭代器
def simple_generator():
    """简单生成器函数，使用yield产生值"""
    yield 1
    yield 2
    yield 3

def countdown(n):
    """倒计时生成器"""
    while n > 0:
        yield n
        n -= 1

def delegating_generator():
    """使用yield from委托子生成器"""
    yield from simple_generator()
    yield from countdown(3)

# 测试代码
if __name__ == "__main__":
    print("简单生成器:")
    for item in simple_generator():
        print(item)  # 输出: 1 2 3

    print("\n倒计时生成器:")
    for num in countdown(5):
        print(num)  # 输出: 5 4 3 2 1

    print("\n委托生成器:")
    for value in delegating_generator():
        print(value)  # 输出: 1 2 3 3 2 1