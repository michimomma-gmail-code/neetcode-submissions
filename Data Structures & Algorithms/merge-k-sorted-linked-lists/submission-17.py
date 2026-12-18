# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        minheap = [(lst.val, i, lst) for i, lst in enumerate(lists) if lst]
        heapq.heapify(minheap)
        
        head = ListNode()
        cur = head
        while minheap:

            val, i, lst = heapq.heappop(minheap)
            cur.next = lst
            if lst.next:
                heapq.heappush(minheap, (lst.next.val, i, lst.next) )

            cur = cur.next

        return head.next