# match value:
#     case 0:
#         ...          # 精确匹配 0
#     case 1 | 2:      # OR模式，匹配 1 或 2
#         ...
#     case _:
#         ...          # 通配符，匹配任何值（默认分支）

#基础数值匹配
def handle_status(code):
    match code:
        case 200:
            return "Success"
        case 404:
            return "Not Found"
        case 500 | 502 | 503:
            return "Server Error"
        case _:
            return f"Unknown status: {code}"

print(handle_status(200))  # "Success"
print(handle_status(502))  # "Server Error"
print(handle_status(999))  # "Unknown status: 999"