# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):

#Approach 1
        # size = 0
        # temp = head

        # while temp:
        #     temp = temp.next
        #     size += 1

        # if size - n == 0:
        #     head = head.next
        #     return head

        # curr = head
        # for i in range(1, size - n):
        #     curr = curr.next

        # curr.next = curr.next.next
        # return head

#Approach 2
        dummy = ListNode(0)
        dummy.next = head

        slow = dummy
        fast = dummy

        for i in range(n):
            fast = fast.next

        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return dummy.next