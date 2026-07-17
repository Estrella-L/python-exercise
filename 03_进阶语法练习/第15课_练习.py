# ==========================================================
# 第 15 课：异常处理与代码组织
# 目标：让程序遇到错误不崩溃，代码更有条理
# 运行：python 第15课_练习.py
# ==========================================================

# ---------- 1. try / except：捕获错误 ----------
# 正常情况下，出错会直接崩溃。用 try/except 可以"接住"错误。
nums = [10, 20, 30]
try:
    print(nums[5])           # 下标越界，会出错
except IndexError:           # 专门接住"下标越界"这种错
    print("下标超出范围了，但程序没崩溃")

# ---------- 2. 常见错误类型 ----------
# IndexError  下标越界     KeyError   字典没这个键
# ValueError  值不合法     ZeroDivisionError 除以 0
d = {"a": 1}
try:
    print(d["b"])
except KeyError:
    print("字典里没有键 b")

try:
    x = 10 / 0
except ZeroDivisionError:
    print("不能除以 0")

# ---------- 3. try / except / else / finally ----------
try:
    n = int("123")           # 把字符串转成整数
except ValueError:
    print("转换失败")
else:
    print("转换成功:", n)     # 没出错时执行
finally:
    print("无论如何都会执行")   # 常用于收尾

# ---------- 4. import：使用别人写好的模块 ----------
import math
print(math.sqrt(16))         # 4.0 开平方
print(math.pi)               # 3.14159...

# 也可以只导入需要的
from math import sqrt
print(sqrt(25))              # 5.0

# ---------- 5. if __name__ == "__main__" 的作用 ----------
# 这行判断"是不是直接运行本文件"。
# 直接运行时才执行里面的代码；被别的文件 import 时不执行。
def main():
    print("这是主程序入口")

if __name__ == "__main__":
    main()

# ==========================================================
# 👉 你的任务：
#   1) 读取列表某个下标，用 try/except 处理越界，
#      越界时打印提示而不是崩溃
#   2) 用 int(input()) 让用户输入数字，输入非数字时用
#      try/except 提示"请输入数字"
#   3) import math，算一算 2 的 10 次方（math.pow）
# ==========================================================
