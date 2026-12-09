# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None: 
            return list2
        if list2 is None: 
            return list1 
        result = list1
        current = list1
        other = list2
        if current.val > other.val:
            result = other
            current = other
            other = list1
        while other is not None and current.next is not None:
            if current.next.val > other.val: 
                temp = current.next
                current.next = other
                current = other
                other = temp
            else: 
                current = current.next
        current.next = other 
        return result

        
        
            