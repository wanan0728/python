# match value:
#     case {"code": c, "msg": m}:
#         ...
#     case {"a": x, **rest}:
#         ...

def handle_response(response):
    match response:
        case {"code": c, "msg": m}:  # 匹配包含code和msg键的字典
            print(f"响应码: {c}, 消息: {m}")
        case {"a": x, **rest}:       # 匹配包含a键的字典，并捕获其他键值
            print(f"'a'的值: {x}, 其他键: {rest.keys()}")
        case _:
            print("未知的响应格式")

# 示例用法
response1 = {"code": 200, "msg": "Success"}
response2 = {"a": 42, "b": "hello", "c": True}

handle_response(response1)  # 输出: 响应码: 200, 消息: Success
handle_response(response2)  # 输出: 'a'的值: 42, 其他键: dict_keys(['b', 'c'])
