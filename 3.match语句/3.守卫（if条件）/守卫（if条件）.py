# match value:
#     case [x, y] if x < y:
#         ...


def check_ordered_pair(pair):
    match pair:
        case [x, y] if x < y:
            print(f"有序对: {x} < {y}")
        case [x, y] if x > y:
            print(f"有序对: {x} > {y}")
        case [x, y]:
            print(f"相等对: {x} == {y}")
        case _:
            print("不是有效的数值对")

# 测试代码
check_ordered_pair([1, 2])   # 输出: 有序对: 1 < 2
check_ordered_pair([3, 2])   # 输出: 有序对: 3 > 2
check_ordered_pair([5, 5])   # 输出: 相等对: 5 == 5