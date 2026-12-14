# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):

        if not head or not head.next:
            return head
        
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        curr = slow.next
        slow.next = None
        prev = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        temp1 = head
        curr = prev

        while curr:
            temp2 = curr.next
            curr.next = temp1.next
            temp1.next = curr
            curr = temp2
            temp1 = temp1.next.next
        
        return head