# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):

        # if head == None:
        #     return None

        # new_head = None
        # temp = head

        # while temp != None:
        #     new_node = ListNode(temp.val)
        #     new_node.next = new_head
        #     new_head = new_node
        #     temp = temp.next
    
        # return new_head

        prev = None
        curr = head
        next = None

        while curr != None:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        head = prev
        return head