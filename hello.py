def greet(name: str) -> str:
    return f"你好，{name}！这是在分支 feat/greeting 上新增的功能。"


def main() -> None:
    print("Hello, World!")
    print("欢迎来到 Orca 全流程练习！")
    print("这是第二次修改，用来练习 git diff。")
    print(greet("学习者"))
    print("Bug: 这是一行已经错误提交的代码")


if __name__ == "__main__":
    main()
