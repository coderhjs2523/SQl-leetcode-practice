# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def deleteNode(self, node):
        
        prev = None
        while node.next:
            node.val = node.next.val
            prev = node
            node = node.next
        
        prev.next = None