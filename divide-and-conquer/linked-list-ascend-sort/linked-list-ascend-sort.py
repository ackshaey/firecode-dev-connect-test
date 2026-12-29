# Linked List Ascend Sort (Divide and conquer, Medium)
# https://firecode.io/problems/py/linked-list-ascend-sort?ref=gh

from typing import Optional
from ListNode import ListNode

class Solution:
    def sort_list(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None
        left = self.sort_list(head)
        right = self.sort_list(mid)
        dummy = ListNode(0)
        tail = dummy
        while left and right:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
        tail.next = left or right
        return dummy.next
