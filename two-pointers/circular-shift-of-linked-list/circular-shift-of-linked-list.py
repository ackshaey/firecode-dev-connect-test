# Circular Shift of Linked List (Two pointers, Medium)
# https://firecode.io/problems/py/circular-shift-of-linked-list?ref=gh

from typing import Optional
from ListNode import ListNode

class ListNode:
    def __init__(self, data: int, next: 'ListNode' = None):
        self.data = data
        self.next = next

class Solution:
    def rotate_right(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return None
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        tail.next = head
        k %= length
        for _ in range(length - k):
            tail = tail.next
        new_head = tail.next
        tail.next = None
        return new_head
