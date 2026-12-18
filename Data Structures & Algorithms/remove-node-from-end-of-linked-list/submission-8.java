/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        if(head == null){
            return head;
        }
        if(head.next == null && n == 1){
            return null;
        }
        ListNode fast = head;
        int i = 0;
        while(fast != null && i < n){
            fast = fast.next;
            i++;
        }

        ListNode prev = null, slow = head;
        while(fast != null){
            fast = fast.next;
            prev = slow;
            slow = slow.next;
        }
        

        

        if (slow == head) {
            head = slow.next;
        }
        else {
            prev.next = slow.next;
        }
        return head;
    }
}
