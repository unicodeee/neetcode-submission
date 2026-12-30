class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(0)
        t = head
        carry = 0
        
        # Include carry in the loop to automatically handle a final extra digit
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            
            SUM = v1 + v2 + carry
            carry = SUM // 10
            remainder = SUM % 10
            
            # Create a new node and link it to the current tail
            t.next = ListNode(remainder)
            t = t.next
            
            # Safely advance l1 and l2 only if they aren't None
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            
        return head.next
