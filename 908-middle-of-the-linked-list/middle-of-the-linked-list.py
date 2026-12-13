# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):

#Approach 1
        # size = 0
        # temp = head
        # while temp:
        #     size += 1
        #     temp = temp.next

        # temp2 = head
        # for i in range(size//2):
        #     temp2 = temp2.next
        
        # return temp2

#Approach 2

        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow