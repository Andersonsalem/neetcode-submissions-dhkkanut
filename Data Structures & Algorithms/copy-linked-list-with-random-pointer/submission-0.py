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
        
        all_nodes = collections.defaultdict(lambda: Node(0))
        all_nodes[None] = None

        curr = head
        while curr:
            all_nodes[curr].val = curr.val
            all_nodes[curr].next = all_nodes[curr.next]
            all_nodes[curr].random = all_nodes[curr.random]
            curr = curr.next
        return all_nodes[head]
