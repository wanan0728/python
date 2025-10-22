#complex：复数，3+4j，属性.real/.imag
# 复数示例
complex_num = 3 + 4j

# 获取实部和虚部
print(complex_num.real)  # 输出3.0
print(complex_num.imag)  # 输出4.0

# 复数运算
complex_num2 = 1 + 2j
print(complex_num + complex_num2)  # 输出(4+6j)
print(complex_num * complex_num2)  # 输出(-5+10j)
print(complex_num.conjugate())    # 输出(3-4j)
print(abs(complex_num))           # 输出5.0，计算模
