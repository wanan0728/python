#捕获模式：case x: 将value绑定到变量x（注意：只要是裸名字就是“绑定”，不是“比较”）。
value = 42

match value:
    case x:
        print(f"捕获到的值: {x}")  # 这里x会被绑定为42