# if/elif/else；链式比较：0 < x < 10
def check_number(x):
    if x < 0:
        print(f"{x} 是负数")
    elif 0 < x < 10:  # 链式比较
        print(f"{x} 是0到10之间的正数")
    elif x == 0:
        print(f"{x} 是零")
    else:
        print(f"{x} 是大于等于10的数")

# 测试代码
check_number(-5)  # -5 是负数
check_number(0)   # 0 是零
check_number(5)   # 5 是0到10之间的正数
check_number(15)  # 15 是大于等于10的数