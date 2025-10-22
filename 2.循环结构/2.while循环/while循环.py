#while循环：条件为真持续执行，注意终止条件
count = 0
while count < 5:  # 当count小于5时持续执行
    print(f"这是第{count+1}次循环")
    count += 1  # 每次循环count加1，确保最终能退出循环
print("循环结束")
