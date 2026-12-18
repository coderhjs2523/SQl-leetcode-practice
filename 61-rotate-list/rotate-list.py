# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):

        if not head or not head.next:
            return head

        length = 0
        temp = head
        
        while temp:
            temp = temp.next
            length += 1

        k = k % length

        if k == 0:
            return head

        curr = head
        prev = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr= next_node

        head = prev
        curr = prev
        prev = None

        while k:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr= next_node
            k -= 1

        start = head
        head = prev

        prev = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr= next_node

        start.next = prev
        return head