# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        minheap = []

        for i, lst in enumerate(lists):
            if lst:
                heapq.heappush(minheap, (lst.val, i) )
#            lst = lst.next
        
        head = ListNode()
        cur = head

        while minheap:

            val, idx = heapq.heappop(minheap)
            cur.next = lists[idx]

            if lists[idx].next:
                lists[idx] = lists[idx].next
                heapq.heappush(minheap, (lists[idx].val, idx) )

            cur = cur.next

        return head.next


