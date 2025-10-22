# 手动构造：contextlib.contextmanager装饰生成器
from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    """文件管理的上下文管理器"""
    try:
        file = open(filename, mode)
        yield file
    finally:
        file.close()

# 使用示例
with file_manager('example.txt', 'w') as f:
    f.write("这是通过contextmanager装饰器写入的内容\n")

@contextmanager
def database_connection(db_name):
    """数据库连接的上下文管理器"""
    print(f"连接到数据库 {db_name}")
    connection = "模拟的数据库连接"  # 实际中这里会创建真实连接
    try:
        yield connection
    finally:
        print(f"关闭数据库 {db_name} 的连接")
        connection = None

# 使用示例
with database_connection('test_db') as conn:
    print(f"使用连接: {conn}")
    # 模拟数据库操作
    print("执行数据库查询...")