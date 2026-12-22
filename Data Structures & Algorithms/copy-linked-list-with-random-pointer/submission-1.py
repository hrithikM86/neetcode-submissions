class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":

        hashmap = {None: None}

        cur = head
        while cur:
            hashmap[cur] = Node(cur.val)
            cur = cur.next

        cur = head
        while cur:
            copy = hashmap[cur]

            copy.next = hashmap[cur.next]
            copy.random = hashmap[cur.random]

            cur = cur.next

        return hashmap[head]