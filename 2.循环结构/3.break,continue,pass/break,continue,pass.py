#break结束当前循环；continue跳过本次迭代；pass占位语句
# break示例
print("break示例:")
for i in range(5):
    if i == 3:
        break  # 当i等于3时结束循环

    print(i)
# continue示例
print("\ncontinue示例:")
for i in range(5):
    if i == 2:
        continue  # 当i等于2时跳过本次迭代
    print(i)

# pass示例
print("\npass示例:")
for i in range(5):
    if i == 1:
        pass  # 什么都不做，只是占位
    print(i)