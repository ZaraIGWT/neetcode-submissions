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
        other = list2
        if list2.val < list1.val:
            result = list2
            other = list1
        current = result
        while current.next is not None and other is not None:
            if current.next.val <= other.val:
                current = current.next
            else: 
                temp = other
                other = current.next
                current.next = temp
        current.next = other
        return result


   

        
        
            