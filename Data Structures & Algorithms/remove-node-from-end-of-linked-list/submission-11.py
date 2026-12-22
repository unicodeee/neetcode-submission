# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast = head, head
        if not head.next:
            return None
        
        prev = slow
        # [1,2,3,4, 5, 6, 7] - 2
        for i in range(n):
            fast = fast.next

        while fast:
            prev = slow
            slow, fast = slow.next, fast.next
        prev.next = slow.next

        if slow == head: head = head.next
        slow = None

        return head
        








            