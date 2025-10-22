# 协议：实现__enter__/__exit__；确保资源妥善释放（文件、锁、网络连接）
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        if exc_type is not None:
            print(f"异常发生: {exc_val}")
        return True  # 抑制异常传播

# 使用示例
with FileManager('example.txt', 'w') as f:
    f.write("这是通过上下文管理器写入的内容\n")

# 自定义数据库连接管理器示例
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None

    def __enter__(self):
        print(f"连接到数据库 {self.db_name}")
        self.connection = "模拟的数据库连接"  # 实际中这里会创建真实连接
        return self.connection

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"关闭数据库 {self.db_name} 的连接")
        self.connection = None
        if exc_type is not None:
            print(f"数据库操作异常: {exc_val}")

# 使用示例
with DatabaseConnection('test_db') as conn:
    print(f"使用连接: {conn}")
    # 模拟数据库操作
    print("执行数据库查询...")