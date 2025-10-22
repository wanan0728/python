#通配符：case _: 忽略并不绑定。
def handle_data(data):
    match data:
        case 0:
            print("Got zero")
        case 1:
            print("Got one")
        case _:  # 通配符，匹配所有其他情况
            print("Got something else")

# 测试代码
handle_data(0)    # 输出: Got zero
handle_data(1)    # 输出: Got one
handle_data(42)   # 输出: Got something else