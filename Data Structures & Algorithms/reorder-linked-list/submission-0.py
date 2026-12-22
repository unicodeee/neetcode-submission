# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        

        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        secondhead = slow.next

        slow.next = None

        # reverse
        curr = secondhead
        prev = None
        while curr:
            c_next = curr.next
            curr.next = prev
            prev = curr
            curr = c_next

        secondhead = prev
        

        curr1 = head
        curr2 = secondhead
        while curr2:
            next1 = curr1.next
            next2 = curr2.next
            
            curr1.next = curr2
            curr2.next = next1

            curr1 = next1
            curr2 = next2
        

        
        
        
        
        