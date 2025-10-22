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
