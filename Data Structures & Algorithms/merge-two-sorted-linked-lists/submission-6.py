# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy
        cur1 = list1
        cur2 = list2

        while cur1 and cur2:
            if cur1.val < cur2.val:
                cur.next = cur1
                cur1 = cur1.next
            else:
                cur.next = cur2
                cur2 = cur2.next
            cur = cur.next
        if cur1:
            cur.next = cur1
        elif cur2:
            cur.next = cur2

        return dummy.next


    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        cur = dummy

        cur1, cur2 = list1, list2

        while cur1 and cur2:
            tmp1 = cur1.next
            tmp2 = cur2.next

            if cur1.val < cur2.val:
                cur.next = cur1
                cur1 = tmp1
            else:
                cur.next = cur2
                cur2 = tmp2

            cur = cur.next

        if cur1:
            cur.next = cur1
        if cur2:
            cur.next = cur2

        return dummy.next            









    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        head = dummy

        while list1 and list2:

            if list1.val < list2.val:
                dummy.next = list1
                list1 = list1.next
            else:
                dummy.next = list2
                list2 = list2.next

            dummy = dummy.next

        
        if list1:
            dummy.next = list1
        
        if list2:
            dummy.next = list2

        return head.next
        












































