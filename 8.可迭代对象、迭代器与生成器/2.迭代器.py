# 迭代器：实现__iter__和__next__，惰性产生数据
class MyIterator:
    """自定义迭代器类"""
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        """返回迭代器自身"""
        return self

    def __next__(self):
        """返回下一个元素，如果没有元素则抛出StopIteration异常"""
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        raise StopIteration

# 测试代码
if __name__ == "__main__":
    my_iter = MyIterator([1, 2, 3])
    for item in my_iter:
        print(item)  # 输出: 1 2 3