#1.数值类型
#int：任意精度整数；字面量进制：0b1010、0o17、0xFF
a = (0b1010)
b = (0o17)
c = (0xFF)
print(a)
print(b)
print(c)


#运算：+ - * / // % **；整除//向下取整
a  = (1 + 2)
b  = (2 - 1)
c  = (2 * 3)
d  = (4 / 2)
e  = (4 // 2)
f  = (4 % 2)
g  = (2 ** 3)
print(a)
print(b)
print(c)
print(d)


#位运算：& | ^ ~ << >>
h = (0b1010 & 0b1100)  # 位与
i = (0b1010 | 0b1100)  # 位或
j = (0b1010 ^ 0b1100)  # 位异或
k = (~0b1010)         # 位取反
l = (0b1010 << 2)     # 左移
m = (0b1010 >> 1)     # 右移
print(h)
print(i)
print(j)
print(k)
print(l)
print(m)


#float：双精度浮点；注意二进制表示误差：0.1 + 0.2 != 0.3
n = 0.1 + 0.2
o = 0.3
print(n)
print(o)
print(n == o)  # 输出False，展示浮点数精度问题


#需要高精度用decimal.Decimal；有理数用fractions.Fraction
from decimal import Decimal
from fractions import Fraction

# 使用Decimal处理高精度浮点数
decimal_num1 = Decimal('0.1')
decimal_num2 = Decimal('0.2')
decimal_result = decimal_num1 + decimal_num2
print(decimal_result)  # 输出0.3
print(decimal_result == Decimal('0.3'))  # 输出True

# 使用Fraction处理有理数
fraction_num1 = Fraction(1, 3)  # 1/3
fraction_num2 = Fraction(1, 6)  # 1/6
fraction_result = fraction_num1 + fraction_num2
print(fraction_result)  # 输出1/2


#bool：True/False，本质是int子类，True==1，False==0
# bool类型示例
bool_true = True
bool_false = False

# bool类型本质是int子类
print(bool_true == 1)    # 输出True
print(bool_false == 0)   # 输出True

# bool运算
print(bool_true and bool_false)  # 输出False
print(bool_true or bool_false)   # 输出True
print(not bool_true)             # 输出False

# bool与其他类型转换
print(bool(1))      # 输出True
print(bool(0))      # 输出False
print(bool(""))     # 输出False
print(bool("abc"))  # 输出True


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

