# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # 1 -> [2 ->] [3 -> 4 ->] 5
        # 1 -> 2   ->  4 -> 3 -> 5
        # one_before -> (reverse list) -> (next one)
        dummy = ListNode(0, head)

        cur = dummy
        for _ in range(left - 1):
            cur = cur.next

        # cur = 2
        one_before = cur
#        print("one before ", one_before.val)
        tail = one_before.next

        cur = cur.next

        prev = None
        print(cur.val)
        for _ in range(right - left + 1):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        # prev = 4
        # cur = 5
#        print(cur.val)
        one_before.next = prev
        tail.next = cur

        return dummy.next


        