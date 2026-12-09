# class Node:
#     def __init__(self, key = None, val = None):
#         self.key, self.val = key, val
#         self.prev = self.next = None

# class LRUCache:

#     def __init__(self, capacity: int):
#         self.capacity = capacity
#         self.cache = {}
#         self.head = Node()
#         self.tail = Node()
#         self.head.next, self.tail.prev = self.tail, self.head

#     def _insert(self, node):
#         # head
#         # head <-> head.next
#         # head <-> node <-> head.next (next)
#         next = self.head.next # tail
#         head = self.head
#         self.head.next, node.next = node, next
# #        self.head.next.prev, node.prev = node, head
#         next.prev, node.prev = node, head
#         print(f'insert tail-1 = {self.tail.prev.key}')

#     def _remove(self, node):
#         # node.prev <-> node <-> node.next
#         # node.prev <-> node.next
#         prev = node.prev
#         next = node.next
#         prev.next, next.prev = next, prev

#     def get(self, key: int) -> int:

#         if key in self.cache:
#             # put this key into after head
#             node = self.cache[key]
#             self._remove(node)
#             self._insert(node)

#             return node.val
#         else:
#             return -1

#     def put(self, key: int, value: int) -> None:

#         if key in self.cache:
#             node = self.cache[key]
#             node.val = value
#             self.get(key)
#             return
        
#         if len(self.cache) == self.capacity:
#             node = self.tail.prev
#             self._remove(node)
#             self.cache.pop(node.key)        
#         # new
#         node = Node(key, value)
#         self.cache[key] = node
#         self._insert(node)


class ListNode:
    def __init__(self, key = None, val = None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    # cache: key -> Node (key, val, prev, next)

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        # node.prev -> node -> node.next
        # node.prev -> node.next
#        print('remove ', node.key, node.val)
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_node(self, node):
        # head -> head.next
        # haad -> node -> head.next
        orig_head_next = self.head.next
        self.head.next, node.next = node, self.head.next
#        node.next = head.next
        orig_head_next.prev = node
        node.prev = self.head

    def get(self, key: int) -> int:
        # if key in in cache, return val
        # o.w., return -1
        # remove the node from DLL, put it to the top

        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._push_node(node)
#            print("get ", node.key, node.val)
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        # if key is in cache, assign new value 
        #   remove the node from DLL, put it to the top
        # o.w., 
        #   if capacity is full, 
        #       remove node from tail
        #       remove key from capacity
        #       create a new node push to the top, and set kv in the cache
        #
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.get(key)
        else:
            if len(self.cache) == self.capacity:
#                print("capacity ", self.capacity, self.cache)
                node = self.tail.prev
                self._remove(node)
                self.cache.pop(node.key)

            newnode = ListNode(key, value)
            self._push_node(newnode)
            self.cache[key] = newnode
#            print("push ", newnode.key, newnode.val)
                





























