# try/except/else/finally
# 基本try-except示例
try:
    result = 10 / 2
    print("除法结果:", result)
except ZeroDivisionError:
    print("不能除以零!")

# try-except-else示例
print("\ntry-except-else示例:")
try:
    num = int(input("请输入一个数字: "))
except ValueError:
    print("这不是一个有效的数字!")
else:
    print(f"你输入的数字是: {num}")

# try-finally示例
print("\ntry-finally示例:")
try:
    file = open("example.txt", "r")
    content = file.read()
    print("文件内容:", content)
except FileNotFoundError:
    print("文件未找到!")
finally:
    print("执行清理操作")
    if 'file' in locals():
        file.close()

# 完整try-except-else-finally示例
print("\n完整try-except-else-finally示例:")
try:
    x = float(input("请输入被除数: "))
    y = float(input("请输入除数: "))
    result = x / y
except ValueError:
    print("请输入有效的数字!")
except ZeroDivisionError:
    print("除数不能为零!")
else:
    print(f"计算结果: {result}")
finally:
    print("计算完成")