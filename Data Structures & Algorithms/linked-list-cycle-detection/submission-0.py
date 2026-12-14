# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        while head:
            if getattr(head, "seen", False):
                return True
            head.seen = True
            head = head.next
        return False