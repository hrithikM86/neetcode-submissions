class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:

        carry = 0

        lenL1 = 0
        cur = l1
        while cur:
            lenL1 += 1
            cur = cur.next

        lenL2 = 0
        cur = l2
        while cur:
            lenL2 += 1
            cur = cur.next

        if lenL1 >= lenL2:
            cur1, cur2 = l1, l2
        else:
            cur1, cur2 = l2, l1

        head = cur1
        prev = None

        while cur2:
            total = cur1.val + cur2.val + carry
            cur1.val = total % 10
            carry = total // 10

            prev = cur1
            cur1 = cur1.next
            cur2 = cur2.next

        while cur1 and carry:
            total = cur1.val + carry
            cur1.val = total % 10
            carry = total // 10

            prev = cur1
            cur1 = cur1.next

        if carry:
            prev.next = ListNode(carry)

        return head