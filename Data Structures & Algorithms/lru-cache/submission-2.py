class Node:
    def __init__(self, key, val, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lruhash = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.lruhash:
            return -1

        node = self.lruhash[key]

        # Remove node from its current position
        prev1 = node.prev
        next1 = node.next

        prev1.next = next1
        next1.prev = prev1

        # Insert node before tail
        prev2 = self.tail.prev

        prev2.next = node
        node.prev = prev2

        node.next = self.tail
        self.tail.prev = node

        return node.val



    def put(self, key: int, value: int) -> None:
        if key in self.lruhash:
            node = self.lruhash[key]
            node.val = value

            prev1 = node.prev
            next1 = node.next

            prev1.next = next1
            next1.prev = prev1

            prev2 = self.tail.prev

            prev2.next = node
            node.prev = prev2

            node.next = self.tail
            self.tail.prev = node

            self.lruhash[key] = node

        else:
            if len(self.lruhash) < self.capacity:
                node = Node(key, value)

                prev2 = self.tail.prev

                prev2.next = node
                node.prev = prev2

                node.next = self.tail
                self.tail.prev = node

                self.lruhash[key] = node

            else:
                leastNode = self.head.next

                del self.lruhash[leastNode.key]

                nextNode = leastNode.next

                self.head.next = nextNode
                nextNode.prev = self.head

                node = Node(key, value)
                prev2 = self.tail.prev

                prev2.next = node
                node.prev = prev2

                node.next = self.tail
                self.tail.prev = node

                self.lruhash[key] = node