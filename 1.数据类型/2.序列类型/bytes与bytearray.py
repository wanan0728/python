#bytes（不可变）与bytearray（可变）：二进制数据；编码解码：s.encode('utf-8')、b.decode('utf-8')。
# bytes示例
b = b"Hello"  # 创建bytes对象
print(b)  # 输出: b'Hello'
print(type(b))  # 输出: <class 'bytes'>

# bytearray示例
ba = bytearray(b"Hello")  # 创建bytearray对象
print(ba)  # 输出: bytearray(b'Hello')
print(type(ba))  # 输出: <class 'bytearray'>

# 编码示例
s = "你好"
encoded = s.encode('utf-8')  # 字符串编码为bytes
print(encoded)  # 输出: b'\xe4\xbd\xa0\xe5\xa5\xbd'

# 解码示例
decoded = encoded.decode('utf-8')  # bytes解码为字符串
print(decoded)  # 输出: 你好

# bytearray可变操作
ba[0] = 65  # 修改第一个字节为ASCII码65('A')
print(ba)  # 输出: bytearray(b'Aello')
