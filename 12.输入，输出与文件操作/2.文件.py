# 文件："t"（默认）、"b"；读写模式：r/w/a/x/+
# 示例1：基本文件读写
# 写入文件
with open('example.txt', 'w') as f:
    f.write("这是第一行文本\n")
    f.write("这是第二行文本\n")

# 读取文件
with open('example.txt', 'r') as f:
    content = f.read()
    print("文件内容:")
    print(content)

# 示例2：二进制文件操作
# 写入二进制文件
with open('binary.bin', 'wb') as f:
    f.write(b'\x00\x01\x02\x03\x04')

# 读取二进制文件
with open('binary.bin', 'rb') as f:
    data = f.read()
    print("\n二进制数据:")
    print(data)

# 示例3：追加模式
with open('example.txt', 'a') as f:
    f.write("这是追加的内容\n")

# 示例4：读写模式(r+)
with open('example.txt', 'r+') as f:
    content = f.read()
    f.seek(0)
    f.write("修改后的第一行\n" + content)

# 示例5：创建新文件模式(x)
try:
    with open('new_file.txt', 'x') as f:
        f.write("这是新创建的文件\n")
except FileExistsError:
    print("文件已存在!")

# 示例6：逐行读取
print("\n逐行读取文件:")
with open('example.txt', 'r') as f:
    for line in f:
        print(line.strip())

# 示例7：使用with语句自动关闭文件
try:
    f = open('example.txt', 'r')
    print(f.read())
finally:
    f.close()
