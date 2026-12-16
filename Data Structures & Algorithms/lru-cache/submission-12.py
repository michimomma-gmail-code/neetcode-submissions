class Node:
    def __init__(self, key=None, val=None, prev=None, nxt=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt
class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.head = Node()
        self.tail = Node()
        self.head.nxt, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        # node.prev -> node -> node.nxt
        # node.prev -> node.nxt
        node.prev.nxt, node.nxt.prev = node.nxt, node.prev

    def _pushTop(self, node):
        # head -> head.nxt
        # head -> node -> head.nxt
        head_nxt = self.head.nxt
        self.head.nxt, node.nxt = node, self.head.nxt
        head_nxt.prev, node.prev = node, self.head

    def get(self, key: int) -> int:
        # if key exists
        # remove the node first
        # put back the node to the top (after head)
        # return the val
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._pushTop(node)
            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        # if key exists
        # -> same as get
        # else
        # at capacity - remove
        # create a new node, push to top (after head)
        # add to cache
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.get(key)
        else:
            if len(self.cache) == self.capacity:
                node = self.tail.prev
                self._remove(node)
                self.cache.pop(node.key)
            node = Node(key, value)
            self.cache[key] = node
            self._pushTop(node)


