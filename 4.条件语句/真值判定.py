# 真值判定：空容器、0、None为假，其余为真；建议显式比较：if x is None:
def check_truth_value(x):
    """检查Python中的真值判定"""
    if x is None:
        print(f"{x} 是None，判定为假")
    elif x == 0:
        print(f"{x} 是0，判定为假")
    elif isinstance(x, (list, dict, set, str, tuple)) and not x:
        print(f"{x} 是空容器，判定为假")
    else:
        print(f"{x} 判定为真")

# 测试代码
check_truth_value(None)  # None 是None，判定为假
check_truth_value(0)     # 0 是0，判定为假
check_truth_value("")    #  是空容器，判定为假