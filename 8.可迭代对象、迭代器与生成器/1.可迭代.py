# 可迭代：实现__iter__返回迭代器或实现__getitem__从0开始
class MyIterable1:
    """通过实现__iter__方法返回迭代器"""
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        return iter(self.data)

class MyIterable2:
    """通过实现__getitem__方法支持从0开始的索引"""
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index]

# 测试代码
if __name__ == "__main__":
    # 测试__iter__实现
    iterable1 = MyIterable1([1, 2, 3])
    for item in iterable1:
        print(item)  # 输出: 1 2 3

    # 测试__getitem__实现
    iterable2 = MyIterable2([4, 5, 6])
    for item in iterable2:
        print(item)  # 输出: 4 5 6