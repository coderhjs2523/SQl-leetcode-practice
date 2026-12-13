# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        
        check = set()
        check.add(head)
        temp = head

        while temp:
            if temp.next in check:
                return True
            check.add(temp.next)
            temp = temp.next
        
        return False