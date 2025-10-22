# match value:
#     case [a, b, c]:           # 长度为3的序列
#         ...
#     case [first, *rest]:      # 剩余匹配
#         ...

def handle_sequence(value):
    match value:
        case [a, b, c]:           # 匹配长度为3的序列
            print(f"获取到3元素序列: {a}, {b}, {c}")
        case [first, *rest]:      # 匹配第一个元素和剩余元素
            print(f"首元素: {first}, 剩余元素: {rest}")
        case _:
            print("未识别的序列模式")

# 示例用法
handle_sequence([1, 2, 3])        # 输出: 获取到3元素序列: 1, 2, 3
handle_sequence([1, 2, 3, 4, 5])  # 输出: 首元素: 1, 剩余元素: [2, 3, 4, 5]
handle_sequence("hello")          # 输出: 未识别的序列模式
