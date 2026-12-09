# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        my_set = set()
        current = head
        my_set.add(head)
        while current is not None: 
            if current.next in my_set:
                return True
            my_set.add(current.next)
            current = current.next
        return False 

        