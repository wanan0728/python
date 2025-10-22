#while-else
#else在“循环未被break打断”时执行。常用于查找：
numbers = [1, 3, 5, 7, 9]
target = 4
i = 0

while i < len(numbers):
    if numbers[i] == target:
        print(f"找到目标数字 {target}")
        break
    i += 1
else:
    print(f"未找到目标数字 {target}")
