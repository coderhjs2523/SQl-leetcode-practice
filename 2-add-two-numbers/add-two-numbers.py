# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def addTwoNumbers(self, l1, l2):

        new_head = None
        curr = None
        carry = 0

        while l1 or l2 or carry:

            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            add_num = total % 10
            carry = total // 10

            if not new_head:
                new_head = ListNode(add_num)
                curr = new_head
            else:
                curr.next = ListNode(add_num)
                curr = curr.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return new_head
