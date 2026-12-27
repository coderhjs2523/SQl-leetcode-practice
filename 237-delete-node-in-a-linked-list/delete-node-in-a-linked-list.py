# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def deleteNode(self, node):
#Approach 1    
        # prev = None
        # while node.next:
        #     node.val = node.next.val
        #     prev = node
        #     node = node.next
        
        # prev.next = None

#Approach 2
        node.val = node.next.val
        node.next = node.next.next