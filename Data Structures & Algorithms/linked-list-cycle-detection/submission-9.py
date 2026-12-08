# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True

        return False




    def hasCycle(self, head: Optional[ListNode]) -> bool:

        cur = head
        cur2 = head

        while cur2 and cur2.next:
            cur = cur.next
            cur2 = cur2.next.next
            if cur == cur2:
                return True

        return False













































