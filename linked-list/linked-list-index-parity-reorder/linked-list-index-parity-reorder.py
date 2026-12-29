# Linked List Index Parity Reorder (Linked list, Easy)
# https://firecode.io/problems/py/linked-list-index-parity-reorder?ref=gh

from typing import Optional
from ListNode import ListNode

class Solution:
    def odd_even_list(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        odd = head
        even = head.next
        even_head = even
        while even is not None and even.next is not None:
            odd.next = even.next
            odd = odd.next
            even.next = odd.next
            even = even.next
        odd.next = even_head
        return head
