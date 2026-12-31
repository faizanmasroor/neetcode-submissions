# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        if not head.next:
            return head
        if not head.next.next:
            result = head.next
            head.next.next = head
            head.next = None
            return result
        prev = head
        curr = head.next
        next = head.next.next
        prev.next = None
        while next:
            print(curr.val)
            curr.next = prev
            prev = curr
            curr = next
            next = next.next
        curr.next = prev
        return curr
        