#转义与原始字符串：r"\n"不转义
# 转义字符示例
print("Hello\nWorld")  # 输出: Hello
                       # World (换行)

# 原始字符串示例
print(r"Hello\nWorld")  # 输出: Hello\nWorld (不转义)

# 其他转义字符示例
print("Tab:\tHello")  # 输出: Tab:    Hello
print("Backslash: \\")  # 输出: Backslash: \
print("Double quote: \"")  # 输出: Double quote: "
print("Single quote: \'")  # 输出: Single quote: '