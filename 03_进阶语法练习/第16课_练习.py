# ==========================================================
# 第 16 课：递归入门
# 目标：理解"函数自己调用自己"，为树/回溯题铺路
# 运行：python 第16课_练习.py
# ==========================================================

# 递归 = 函数在自己内部再调用自己。
# 两个必备要素：
#   ① 终止条件（base case）：什么时候停下来，不再往下递归
#   ② 递归调用：把大问题拆成更小的同类问题

# ---------- 1. 经典例子：阶乘 n! = n × (n-1) × ... × 1 ----------
def factorial(n):
    if n <= 1:               # ① 终止条件：1! = 1
        return 1
    return n * factorial(n - 1)   # ② 把 n! 拆成 n × (n-1)!

print(factorial(5))          # 120（5×4×3×2×1）

# 执行过程（帮助理解）：
# factorial(5) = 5 * factorial(4)
#              = 5 * (4 * factorial(3))
#              = 5 * (4 * (3 * factorial(2)))
#              = 5 * (4 * (3 * (2 * factorial(1))))
#              = 5 * 4 * 3 * 2 * 1 = 120

# ---------- 2. 求 1 加到 n 的和 ----------
def sum_to(n):
    if n == 0:               # 终止条件
        return 0
    return n + sum_to(n - 1) # 拆成 n + (前面的和)

print(sum_to(100))           # 5050

# ---------- 3. 斐波那契数列 ----------
# 规律：第 n 项 = 前两项之和；前两项是 0 和 1
def fib(n):
    if n < 2:                # 终止条件：fib(0)=0, fib(1)=1
        return n
    return fib(n - 1) + fib(n - 2)

for i in range(10):
    print(fib(i), end=" ")   # 0 1 1 2 3 5 8 13 21 34
print()

# ---------- 4. 用递归遍历链表（联系刷题）----------
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def print_list(node):
    if node is None:         # 终止条件：走到末尾
        return
    print(node.val)
    print_list(node.next)    # 递归处理下一个节点

a = ListNode(1, ListNode(2, ListNode(3)))
print_list(a)               # 1 2 3

# ==========================================================
# ⚠️ 递归一定要有终止条件，否则会无限递归直到报错（栈溢出）。
#
# 👉 你的任务：
#   1) 用递归求 1 加到 n 的和（自己再写一遍）
#   2) 用递归计算 x 的 n 次方（power(x, n)）
#   3) 用递归求列表元素之和（提示：第一个 + 剩下的和）
# ==========================================================
