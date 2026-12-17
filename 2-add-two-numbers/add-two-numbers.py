# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):

        temp1 = l1
        temp2 = l2
        new_head = None
        carry = 0
        curr = None

        while temp1 and temp2:
            total = temp1.val + temp2.val + carry
            add_num = total % 10
            carry = total / 10
            
            new_node = ListNode(add_num)
            
            if not new_head:
                new_head = new_node
            else:
                curr.next = new_node
            curr = new_node

            temp1 = temp1.next
            temp2 = temp2.next
        
        while temp1:
            total = temp1.val + carry
            add_num = total % 10
            carry = total / 10
            
            new_node = ListNode(add_num)
            
            if not new_head:
                new_head = new_node
            else:
                curr.next = new_node
            curr = new_node

            temp1 = temp1.next

        while temp2:
            total = temp2.val + carry
            add_num = total % 10
            carry = total / 10
            
            new_node = ListNode(add_num)
            
            if not new_head:
                new_head = new_node
            else:
                curr.next = new_node
            curr = new_node

            temp2 = temp2.next
        
        if carry != 0:
            new_node = ListNode(carry)
            curr.next = new_node

        return new_head