# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # dummy -> 1 ->  2  -> (3 -> 4 -> 5) -> 6 -> 7 -> 8
        # dummy -> 1 -> [2] -> (5 -> 4 -> 3) -> 6 -> 7 -> 8
        #               [2].next          3.next 
        dummy = ListNode(0, head)
        cur = dummy
        for _ in range(left - 1):
            cur = cur.next

        before = cur
#        print(before.val)
        tail = cur = cur.next

        prev = None
        for _ in range(right - left + 1):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
#        print("cur = ", cur.val, " prev = ", prev.val)
        before.next = prev
        tail.next = cur

        return dummy.next
