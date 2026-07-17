# ==========================================================
# 第 8 课：类 class 入门
# 目标：理解对象、属性、方法（够用即可，为链表题铺路）
# 运行：python 第8课_练习.py
# ==========================================================

# ---------- 1. 定义一个最简单的类 ----------
class Student(object):
    # __init__ 是构造函数：创建对象时自动执行，用来设置初始属性
    def __init__(self, name, score):
        self.name = name        # self 代表"这个对象自己"
        self.score = score      # self.score 是存在对象身上的属性

# 创建对象（此刻 __init__ 自动执行）
s1 = Student("小明", 90)
s2 = Student("小红", 85)

# 用 . 访问对象的属性
print(s1.name, s1.score)        # 小明 90
print(s2.name, s2.score)        # 小红 85

# ---------- 2. 给类加"方法"（对象能做的事）----------
class Dog(object):
    def __init__(self, name):
        self.name = name

    def bark(self):             # 方法：第一个参数也是 self
        print(self.name + ": 汪汪!")

d = Dog("旺财")
d.bark()                        # 旺财: 汪汪!

# ---------- 3. 属性可以修改 ----------
s1.score = 95                   # 直接改属性
print(s1.name, "的新分数:", s1.score)

# ---------- 4. 重点：链表节点 ListNode ----------
# 刷链表题时会反复用到，务必理解
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val          # 这个节点存的值
        self.next = next        # 指向下一个节点，默认 None

# 手动把 1 -> 2 -> 3 串起来
a = ListNode(1)
b = ListNode(2)
c = ListNode(3)
a.next = b                      # a 后面接 b
b.next = c                      # b 后面接 c

# 遍历这条链表
cur = a
while cur is not None:
    print(cur.val)              # 依次打印 1, 2, 3
    cur = cur.next              # 跳到下一个节点

# ==========================================================
# 👉 你的任务：
#   1) 写一个 Circle 类，__init__ 接收半径 r，
#      加一个方法 area() 返回圆面积（3.14 * r * r）
#   2) 创建一个半径为 5 的圆，打印它的面积
#   3) 自己动手把 4 -> 5 -> 6 用 ListNode 串起来并遍历打印
# ==========================================================
