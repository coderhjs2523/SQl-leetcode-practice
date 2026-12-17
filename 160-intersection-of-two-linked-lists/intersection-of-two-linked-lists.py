# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        
        check = set()
        temp1 = headA
        temp2 = headB
        
        while temp1 or temp2:

            if temp1:
                check.add(temp1)

            if temp2 in check:
                return temp2
            
            if temp1:
                temp1 = temp1.next
            
            if temp2:
                temp2 = temp2.next

        temp2 = headB
        while temp2:
            if temp2 in check:
                return temp2
            
            temp2 = temp2.next

        return None