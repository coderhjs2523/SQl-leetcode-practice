# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        new_head = None
        temp = head
        while temp != None:
            new_node = ListNode(temp.val)
            new_node.next = new_head
            new_head = new_node
            temp = temp.next
        
        temp1 = head
        temp2 = new_head
        while temp1 != None:
            if temp1.val != temp2.val:
                return False
            temp1 = temp1.next
            temp2 = temp2.next
        return True