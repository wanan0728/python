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