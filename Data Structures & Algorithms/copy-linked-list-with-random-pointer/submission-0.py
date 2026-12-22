"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)

        cur1 = dummy
        cur2 = head
        cur3 = head

        hashmap = {}

        while cur2:
            cur1.next = Node(cur2.val)
            cur1 = cur1.next
            hashmap[cur2] = cur1
            cur2 = cur2.next

        cur4 = dummy.next

        while cur4:
            if not cur3.random:
                print(cur3.val, cur3.random)
                cur4.random = None
            else:
                cur4.random = hashmap[cur3.random]
            cur4 = cur4.next
            cur3 = cur3.next


        return dummy.next

            
        