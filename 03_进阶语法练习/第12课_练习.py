# ==========================================================
# 第 12 课：字典进阶
# 目标：把字典用得更顺手（计数、遍历、默认值）
# 运行：python 第12课_练习.py
# ==========================================================

scores = {"小明": 90, "小红": 85, "小刚": 78}

# ---------- 1. get：取不到时给默认值 ----------
print(scores.get("小明"))        # 90
print(scores.get("小美"))        # None
print(scores.get("小美", 0))     # 0（指定默认值，避免报错）

# ---------- 2. 遍历：keys / values / items ----------
for name in scores.keys():       # 所有键
    print("名字:", name)

for score in scores.values():    # 所有值
    print("分数:", score)

for name, score in scores.items():   # 键和值一起
    print(name, "->", score)

# ---------- 3. 用字典计数（超高频套路）----------
text = "banana"
counts = {}
for ch in text:
    # 如果 ch 已经有了就取原值，没有就当 0，然后 +1
    counts[ch] = counts.get(ch, 0) + 1
print(counts)                    # {'b': 1, 'a': 3, 'n': 2}

# ---------- 4. Counter：更省事的计数工具 ----------
from collections import Counter
counts2 = Counter("banana")
print(counts2)                   # Counter({'a': 3, 'n': 2, 'b': 1})
print(counts2.most_common(1))    # 出现最多的：[('a', 3)]

# ---------- 5. defaultdict：自带默认值的字典 ----------
from collections import defaultdict
groups = defaultdict(list)       # 值默认是一个空列表
groups["水果"].append("苹果")     # 不用先判断键存不存在
groups["水果"].append("香蕉")
print(dict(groups))              # {'水果': ['苹果', '香蕉']}

# ==========================================================
# 👉 你的任务：
#   1) 用 get 统计字符串 "mississippi" 里每个字母出现次数
#   2) 用 Counter 找出上面字符串里出现最多的字母
#   3) 遍历 scores，打印所有分数 >= 80 的人的名字
# ==========================================================
