# Palindrome Linked List (Two pointers, Medium)
# https://firecode.io/problems/py/palindrome-linked-list?ref=gh

from ListNode import ListNode

class Solution:
    def is_palindrome(self, head: ListNode) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        while slow:
            next_node = slow.next
            slow.next = prev
            prev = slow
            slow = next_node
        while prev:
            if head.data != prev.data:
                return False
            head = head.next
            prev = prev.next
        return True
