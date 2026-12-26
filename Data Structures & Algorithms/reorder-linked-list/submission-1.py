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
        
        second = slow.next


        curr = second
        prev = None
        

        # 0,1,2,3,4,5 - 7

        while curr:
            cont = curr.next
            curr.next = prev
            prev = curr
            curr = cont
            
            

        slow.next = None
        second = prev
        first = head
        while second:
            n1 = first.next
            n2 = second.next

            first.next = second
            second.next = n1
            second = n2
            first = n1
        

        

            
        

        
            