# 匹配顺序：自上而下，首次匹配即生效。
def process_value(value):
    match value:
        case 0:
            print("匹配到0")
        case 1 | 2 | 3:
            print("匹配到1-3之间的数字")
        case str() as s if len(s) < 5:
            print(f"匹配到短字符串: {s}")
        case str() as s:
            print(f"匹配到长字符串: {s}")
        case _:
            print("未匹配到任何模式")

# 测试代码
process_value(0)          # 输出: 匹配到0
process_value(2)          # 输出: 匹配到1-3之间的数字
process_value("hi")       # 输出: 匹配到短字符串: hi
process_value("hello")    # 输出: 匹配到长字符串: hello
process_value(10)         # 输出: 未匹配到任何模式