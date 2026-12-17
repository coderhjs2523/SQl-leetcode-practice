# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        
        size = 0
        temp = head

        while temp:
            temp = temp.next
            size += 1

        if size - n == 0:
            head = head.next
            return head

        curr = head
        for i in range(1, size - n):
            curr = curr.next

        curr.next = curr.next.next
        return head