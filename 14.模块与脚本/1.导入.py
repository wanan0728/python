# 导入：import m、from m import name as alias；搜索路径：sys.path
# 示例1：基本导入
import math
print("圆周率:", math.pi)

# 示例2：导入特定内容
from random import randint
print("随机数:", randint(1, 100))

# 示例3：导入并重命名
from datetime import datetime as dt
print("当前时间:", dt.now())

# 示例4：导入多个内容
from os import path, getcwd
print("当前工作目录:", getcwd())
print("路径拼接:", path.join('folder', 'file.txt'))

# 示例5：查看和修改模块搜索路径
import sys
print("\n模块搜索路径:")
for p in sys.path:
    print(p)

# 添加自定义路径
sys.path.append('/custom/path')
print("\n添加后的模块搜索路径:")
for p in sys.path:
    print(p)

# 示例6：相对导入（在包内使用）
# from . import module_in_same_package
# from .. import module_in_parent_package

# 示例7：导入所有内容（不推荐）
from math import *
print("\n使用math模块的所有内容:")
print("平方根:", sqrt(16))
print("正弦值:", sin(0.5))