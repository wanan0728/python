# 控制台：input()返回str，需显式转换；print(obj, sep=" ", end="\n", file=sys.stdout, flush=False)
# 示例1：基本输入输出
name = input("请输入您的名字: ")
age = int(input("请输入您的年龄: "))  # 需要显式转换为int
print("您好,", name, "!", sep="")  # 使用sep参数控制分隔符
print(f"您的年龄是: {age}岁")  # 使用f-string格式化输出

# 示例2：控制输出格式
numbers = [1, 2, 3, 4, 5]
print(*numbers, sep=", ", end="!\n")  # 输出: 1, 2, 3, 4, 5!

# 示例3：多类型输入处理
try:
    weight = float(input("请输入您的体重(kg): "))
    height = float(input("请输入您的身高(m): "))
    bmi = weight / (height ** 2)
    print(f"您的BMI指数是: {bmi:.2f}")  # 保留两位小数
except ValueError:
    print("请输入有效的数字!")

# 示例4：使用print的file参数重定向输出
import sys
with open('output.txt', 'w') as f:
    print("这段文字将被写入文件", file=f)
    print("而不是显示在控制台", file=f)

# 示例5：flush参数的使用
import time
print("正在处理...", end="", flush=True)  # 立即刷新输出
time.sleep(2)  # 模拟耗时操作
print("完成!")