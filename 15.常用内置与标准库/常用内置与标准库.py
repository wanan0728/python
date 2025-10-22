# math（数学）
# random（随机）
# time/datetime（时间处理）
# sys/os/pathlib（系统/路径）
# itertools（迭代器工具）
# functools（函数工具，如lru_cache）
# collections（Counter, deque, defaultdict, namedtuple）

import math
import random
import time
import datetime
import sys
import os
import pathlib
import itertools
import functools
import collections

# math 示例
print("圆周率:", math.pi)
print("平方根:", math.sqrt(16))
print("正弦值:", math.sin(math.pi/2))

# random 示例
print("随机整数:", random.randint(1, 100))
print("随机选择:", random.choice(['a', 'b', 'c']))
print("随机样本:", random.sample(range(100), 5))

# time/datetime 示例
print("当前时间戳:", time.time())
print("本地时间:", time.localtime())
print("格式化时间:", time.strftime("%Y-%m-%d %H:%M:%S"))
print("当前日期时间:", datetime.datetime.now())

# sys/os/pathlib 示例
print("Python路径:", sys.path)
print("当前工作目录:", os.getcwd())
print("路径拼接:", os.path.join('dir', 'file.txt'))
print("Path对象:", pathlib.Path('.').absolute())

# itertools 示例
print("无限计数器前5项:", list(itertools.islice(itertools.count(10), 5)))
print("循环迭代前5项:", list(itertools.islice(itertools.cycle('ABC'), 5)))
print("排列组合:", list(itertools.combinations('ABCD', 2)))

# functools 示例
@functools.lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)
print("斐波那契数列(30):", fib(30))

# collections 示例
print("计数器:", collections.Counter('abracadabra'))
print("双端队列:", collections.deque(range(5), maxlen=5))
print("默认字典:", collections.defaultdict(int)['key'])
Point = collections.namedtuple('Point', ['x', 'y'])
p = Point(11, y=22)
print("命名元组:", p.x, p.y)