#for-else
#else在“循环未被break打断”时执行。常用于查找：
# 示例1：查找质数
for n in range(2, 10):
    for x in range(2, n):
        if n % x == 0:
            print(n, '等于', x, '*', n//x)
            break
    else:
        # 循环未被break打断时执行
        print(n, '是质数')

# 示例2：查找列表中的元素
fruits = ['apple', 'banana', 'orange']
search_for = 'pear'

for fruit in fruits:
    if fruit == search_for:
        print("找到了", search_for)
        break
else:
    # 循环未被break打断时执行
    print("没有找到", search_for)

