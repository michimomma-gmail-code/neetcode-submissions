# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # 1 -> 2 -> 3 -> 4 
        # 1 -> 3 -> 2 -> 4
        dummy = ListNode(0, head)
        left_prev = dummy
        for _ in range(left - 1):
            left_prev = left_prev.next

        tail = cur = left_prev.next
        prev = None
        for _ in range(right - left + 1):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        
        left_prev.next = prev
        tail.next = cur

        return dummy.next
