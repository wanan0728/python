# 适用场景：解析结构化数据（JSON/AST/协议包）、替代复杂多层if-elif
def parse_http_response(response):
    """使用match-case解析HTTP响应"""
    match response:
        case {"status": 200, "data": data}:
            print(f"请求成功，数据: {data}")
        case {"status": 404}:
            print("资源未找到")
        case {"status": 500, "error": error}:
            print(f"服务器错误: {error}")
        case {"status": status} if 400 <= status < 500:
            print(f"客户端错误: {status}")
        case {"status": status} if 500 <= status < 600:
            print(f"服务器错误: {status}")
        case _:
            print("未知响应格式")

# 测试JSON数据解析
response1 = {"status": 200, "data": {"user": "Alice"}}
response2 = {"status": 404}
response3 = {"status": 500, "error": "Internal Server Error"}
response4 = {"status": 403}
response5 = {"status": 503}
response6 = {"foo": "bar"}

parse_http_response(response1)  # 请求成功，数据: {'user': 'Alice'}
parse_http_response(response2)  # 资源未找到
parse_http_response(response3)  # 服务器错误: Internal Server Error
parse_http_response(response4)  # 客户端错误: 403
parse_http_response(response5)  # 服务器错误: 503
parse_http_response(response6)  # 未知响应格式