class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.head = Node(0, 0)  # Least recently used side
        self.tail = Node(0, 0)  # Most recently used side

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert_at_tail(self, node):
        previous = self.tail.prev

        previous.next = node
        node.prev = previous

        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]

        self.remove(node)
        self.insert_at_tail(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self.remove(node)
            self.insert_at_tail(node)
            return

        node = Node(key, value)
        self.cache[key] = node
        self.insert_at_tail(node)

        if len(self.cache) > self.capacity:
            least_recently_used = self.head.next

            self.remove(least_recently_used)
            del self.cache[least_recently_used.key]