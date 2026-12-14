# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        minheap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapq.heapify(minheap)
        
        head = ListNode()
        cur = head

        while minheap:

            val, i, node = heapq.heappop(minheap)
            cur.next = node

            if node.next:
                heapq.heappush(minheap, (node.next.val, i, node.next) )

            cur = cur.next

        return head.next


