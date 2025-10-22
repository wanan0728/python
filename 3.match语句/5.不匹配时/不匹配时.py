# 不匹配时：若无case _，则什么也不执行（不会抛异常）。
def process_value(value):
    match value:
        case 1:
            print("匹配到1")
        case 2:
            print("匹配到2")
        # 这里故意不写case _分支

# 测试代码
process_value(1)  # 输出: 匹配到1
process_value(2)  # 输出: 匹配到2
process_value(3)  # 无输出，不会报错