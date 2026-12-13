# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        
        check = set()
        temp = head

        while temp:
            if temp in check:
                return True
            check.add(temp)
            temp = temp.next
        
        return False