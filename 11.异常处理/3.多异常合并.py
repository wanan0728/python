# 多异常合并：except (TypeError, ValueError):
# 示例1：处理多种类型异常
def convert_to_int(value):
    try:
        return int(value)
    except (TypeError, ValueError) as e:
        print(f"转换失败: {e}")
        return None

# 测试示例1
print("测试convert_to_int函数:")
print(convert_to_int("123"))    # 正常转换
print(convert_to_int("abc"))    # ValueError
print(convert_to_int([1, 2]))   # TypeError
print(convert_to_int(None))     # TypeError

# 示例2：文件操作中的多异常处理
def read_file(filename):
    try:
        with open(filename, 'r') as f:
            return f.read()
    except (FileNotFoundError, PermissionError, IsADirectoryError) as e:
        print(f"文件操作错误: {e}")
        return None

# 测试示例2
print("\n测试read_file函数:")
print(read_file("existing_file.txt"))   # 假设文件存在
print(read_file("nonexistent_file.txt"))  # FileNotFoundError
print(read_file("/root/"))              # PermissionError 或 IsADirectoryError

# 示例3：网络请求中的多异常处理
import requests

def fetch_url(url):
    try:
        response = requests.get(url, timeout=5)
        return response.text
    except (requests.exceptions.Timeout,
            requests.exceptions.ConnectionError,
            requests.exceptions.TooManyRedirects) as e:
        print(f"网络请求错误: {e}")
        return None

# 测试示例3
print("\n测试fetch_url函数:")
print(fetch_url("https://www.example.com"))  # 正常请求
print(fetch_url("https://nonexistent.url"))  # ConnectionError