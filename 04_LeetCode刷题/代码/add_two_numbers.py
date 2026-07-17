# LeetCode 2. 两数相加（Add Two Numbers）完整可运行示例

# ============================================================
# 第一部分：链表节点的定义（LeetCode 会自带，这里我们自己写一份用于测试）
# ============================================================
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val      # 这个节点存的数字
        self.next = next    # 指向下一个节点，默认 None（没有下一个）


# ============================================================
# 第二部分：核心解法
# ============================================================
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: ListNode
        :type l2: ListNode
        :rtype: ListNode
        """
        dummy = ListNode(0)   # 哑节点(dummy)：一个占位的头，方便后面统一处理
        cur = dummy           # cur 用来"往后接新节点"的指针，先站在 dummy 上
        carry = 0             # carry 进位，初始为 0

        # 只要两条链还有没走完的，或者还有进位没处理完，就继续
        while l1 is not None or l2 is not None or carry != 0:
            # 取出当前位的数字，如果某条链已经走完(None)，就当作 0
            x = l1.val if l1 is not None else 0
            y = l2.val if l2 is not None else 0

            total = x + y + carry     # 当前位相加，再加上上一位的进位
            carry = total // 10       # 求进位：整除 10（比如 15 // 10 = 1）
            digit = total % 10        # 求这一位保留的数：取余 10（比如 15 % 10 = 5）

            cur.next = ListNode(digit)  # 造一个新节点存这一位，接到结果链后面
            cur = cur.next              # cur 往后移动一位

            # 两条链各自往后走一步（如果还没到头）
            if l1 is not None:
                l1 = l1.next
            if l2 is not None:
                l2 = l2.next

        return dummy.next    # dummy 是占位的，真正的头是它的下一个


# ============================================================
# 第三部分：辅助函数（方便测试，LeetCode 上不需要写）
# ============================================================
def build_list(values):
    """把普通列表 [2,4,3] 变成链表，返回头节点"""
    dummy = ListNode(0)
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def print_list(head):
    """把链表打印成 [2, 4, 3] 这样的形式"""
    result = []
    cur = head
    while cur is not None:
        result.append(cur.val)
        cur = cur.next
    return result


# ============================================================
# 第四部分：用题目的三个例子测试
# ============================================================
if __name__ == "__main__":
    s = Solution()

    # 例子 1: 342 + 465 = 807
    l1 = build_list([2, 4, 3])
    l2 = build_list([5, 6, 4])
    print("例1:", print_list(s.addTwoNumbers(l1, l2)))   # 期望 [7, 0, 8]

    # 例子 2: 0 + 0 = 0
    l1 = build_list([0])
    l2 = build_list([0])
    print("例2:", print_list(s.addTwoNumbers(l1, l2)))   # 期望 [0]

    # 例子 3: 9999999 + 9999 = 10009998
    l1 = build_list([9, 9, 9, 9, 9, 9, 9])
    l2 = build_list([9, 9, 9, 9])
    print("例3:", print_list(s.addTwoNumbers(l1, l2)))   # 期望 [8,9,9,9,0,0,0,1]
