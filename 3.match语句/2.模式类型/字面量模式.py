#字面量模式：case 0, case "ok"
def handle_status(status):
    match status:
        case 0:
            print("状态正常")
        case "ok":
            print("操作成功")
        case _:
            print(f"未知状态: {status}")

# 测试代码
handle_status(0)     # 输出: 状态正常
handle_status("ok")  # 输出: 操作成功
handle_status(404)   # 输出: 未知状态: 404