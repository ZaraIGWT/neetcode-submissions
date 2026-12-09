# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def helper (self, seen, node):
        if node is None: 
            return False
        if node in seen:
            return True
        seen.add(node)
        return False or self.helper(seen, node.next)

    def hasCycle(self, head: Optional[ListNode]) -> bool:
        my_set = set()
        return self.helper(my_set,head)



        