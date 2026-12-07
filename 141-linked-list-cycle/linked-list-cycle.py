# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        
        if head == None:
            return False
        
        check = set()
        check.add(head)
        temp = head

        while temp != None:
            if temp.next in check:
                return True
            check.add(temp.next)
            temp = temp.next
        
        return False