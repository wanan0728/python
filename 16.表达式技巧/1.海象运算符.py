# 海象运算符:=（3.8+）：赋值并返回值，减少重复计算：
# while (line := f.readline()):
#     ...

# 示例1：读取文件内容
with open('example.txt', 'r') as f:
    while (line := f.readline()):
        print(line.strip())

# 示例2：在列表推导式中使用
numbers = [1, 2, 3, 4, 5]
squared = [n_sq := n**2 for n in numbers]
print(f"平方数列表: {squared}, 最后一个平方数: {n_sq}")

# 示例3：在条件判断中使用
if (user_input := input("请输入一个数字: ")).isdigit():
    print(f"你输入的数字是: {user_input}")
else:
    print("输入的不是数字")

# 示例4：减少重复计算
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
if (n := len(data)) > 5:
    print(f"列表长度{n}大于5")

# 示例5：在正则表达式中使用
import re
text = "Hello, my email is example@example.com"
if (match := re.search(r'[\w\.-]+@[\w\.-]+', text)):
    print(f"找到邮箱: {match.group()}")