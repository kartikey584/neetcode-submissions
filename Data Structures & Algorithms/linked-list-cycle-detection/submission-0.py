# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        check = []
        current = head

        while current:

            if current.next in check:
                return True
            else:
                check.append(current.next)
            current = current.next
        return False