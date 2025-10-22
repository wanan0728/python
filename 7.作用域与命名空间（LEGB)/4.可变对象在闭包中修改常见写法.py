# 可变对象在闭包中修改常见写法：用nonlocal或容器包裹
def counter_with_nonlocal():
    """使用nonlocal修改闭包中的变量"""
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

def counter_with_list():
    """使用列表容器修改闭包中的变量"""
    count = [0]  # 使用可变对象（列表）包裹

    def increment():
        count[0] += 1
        return count[0]

    return increment

# 测试代码
nonlocal_counter = counter_with_nonlocal()
print(nonlocal_counter())  # 输出: 1
print(nonlocal_counter())  # 输出: 2

list_counter = counter_with_list()
print(list_counter())  # 输出: 1
print(list_counter())  # 输出: 2