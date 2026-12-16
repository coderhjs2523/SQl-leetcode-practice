# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        if head == None or head.next == None:
            return head
        
        curr = head
        start = None
        i = 1
        while i < left:
            start = curr
            curr = curr.next
            i += 1

        # for i in range(left - 1):
        #     if curr == None:
        #         curr = head
        #     else:
        #         curr = curr.next
        #     right -= 1
        
        prev = None
        count = 0
        while count != right - left + 1:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
            count += 1

        # start = curr
        # if curr:
        #     curr = curr.next
        # else:
        #     curr = head
            
        # prev = None
        # while right and curr:
        #     next_node = curr.next
        #     curr.next = prev
        #     prev = curr
        #     curr = next_node
        #     right -= 1
            
        if start:
            start.next.next = curr
            start.next = prev
            return head
        else:
            head.next = curr
            return prev