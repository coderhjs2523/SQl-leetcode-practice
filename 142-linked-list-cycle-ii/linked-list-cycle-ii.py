# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        
        check = set()
        temp = head

        while temp != None:
            if temp in check:
                return temp
            check.add(temp)
            temp = temp.next
        return None