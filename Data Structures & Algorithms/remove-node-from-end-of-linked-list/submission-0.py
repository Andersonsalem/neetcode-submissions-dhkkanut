# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        first, second = head, head
        diff = 0

        while second:
            if diff < n + 1:
                second = second.next
                diff += 1
            else:
                second = second.next
                first = first.next

        if diff == n:
            return head.next

        first.next = first.next.next
        return head