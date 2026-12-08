class Node:
  __slots__ = ("key", "val", "prev", "next")

  def __init__(self, key: int = 0, val: int = 0):
    self.key = key
    self.val = val
    self.prev = None
    self.next = None


class LRUCache:

  def __init__(self, capacity: int):
    self.cap = capacity
    self.cache = {}  # key -> Node

    # Sentinel nodes: left = LRU end, right = MRU end
    self.left = Node()
    self.right = Node()
    self.left.next = self.right
    self.right.prev = self.left

  def _remove(self, node: Node) -> None:
    prev, nxt = node.prev, node.next
    prev.next = nxt
    nxt.prev = prev

  def _insert(self, node: Node) -> None:
    prev, nxt = self.right.prev, self.right
    prev.next = nxt.prev = node
    node.prev = prev
    node.next = nxt

  def get(self, key: int) -> int:
    if key in self.cache:
      node = self.cache[key]
      self._remove(node)
      self._insert(node)
      return node.val
    return -1

  def put(self, key: int, value: int) -> None:
    if key in self.cache:
      node = self.cache[key]
      node.val = value
      self._remove(node)
      self._insert(node)
      return

    node = Node(key, value)
    self.cache[key] = node
    self._insert(node)

    if len(self.cache) > self.cap:
      lru = self.left.next
      self._remove(lru)
      del self.cache[lru.key]
