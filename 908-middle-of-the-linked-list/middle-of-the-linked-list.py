# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        size = 0
        temp = head
        while temp != None:
            size += 1
            temp = temp.next

        temp2 = head

        for i in range(size//2):
            temp2 = temp2.next
        
        return temp2