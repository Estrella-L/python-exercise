# ==========================================================
# 第 13 课：函数进阶
# 目标：写更灵活的函数（默认参数、多返回值、*args、lambda）
# 运行：python 第13课_练习.py
# ==========================================================

# ---------- 1. 默认参数 ----------
def greet(name, greeting="你好"):    # greeting 有默认值
    print(greeting + "，" + name)

greet("小明")                # 你好，小明
greet("小红", "早上好")        # 早上好，小红

# ---------- 2. 多返回值（其实是返回元组）----------
def min_max(nums):
    return min(nums), max(nums)

lo, hi = min_max([4, 1, 7])  # 用两个变量分别接住
print("最小", lo, "最大", hi)

# ---------- 3. *args：接收任意多个位置参数 ----------
def add_all(*args):          # args 会变成一个元组
    total = 0
    for x in args:
        total += x
    return total

print(add_all(1, 2, 3))      # 6
print(add_all(1, 2, 3, 4, 5))# 15

# ---------- 4. **kwargs：接收任意多个"键=值"参数 ----------
def show_info(**kwargs):     # kwargs 会变成一个字典
    for key, value in kwargs.items():
        print(key, ":", value)

show_info(name="小明", age=18, city="北京")

# ---------- 5. 局部变量 vs 全局变量 ----------
x = 10                       # 全局变量
def foo():
    x = 99                   # 这是函数内部的"局部" x，不影响外面
    print("函数内 x =", x)
foo()
print("函数外 x =", x)        # 还是 10

# ---------- 6. lambda：一次性的小函数 ----------
# 普通写法
def double(n):
    return n * 2
# lambda 写法（等价）
double2 = lambda n: n * 2
print(double(5), double2(5)) # 10 10

# lambda 常配合排序 key 使用
words = ["ccc", "a", "bb"]
print(sorted(words, key=lambda w: len(w)))  # 按长度排

# ==========================================================
# 👉 你的任务：
#   1) 写函数 stats(nums)，同时返回列表的和与平均值
#   2) 写函数 add_all 用 *args 求任意多个数的和（自己再写一遍）
#   3) 用 lambda + sorted 把 [(1,"b"),(3,"a"),(2,"c")]
#      按第二个元素（字母）排序
# ==========================================================
