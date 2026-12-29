# Sum Linked Lists as Reversed Integers (Math, Easy)
# https://firecode.io/problems/py/sum-linked-lists-as-reversed-integers?ref=gh

from typing import Optional
from ListNode import ListNode

class Solution:
    def add_two_numbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        carry = 0
        while l1 or l2 or carry:
            total = carry
            if l1:
                total += l1.data
                l1 = l1.next
            if l2:
                total += l2.data
                l2 = l2.next
            carry = total // 10
            tail.next = ListNode(total % 10)
            tail = tail.next
        return dummy.next
