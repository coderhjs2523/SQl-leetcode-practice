# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        map = {}
        temp = head
        while temp:
            if temp.val in map:
                map[temp.val] += 1
            else:
                map[temp.val] = 1

            temp = temp.next

        temp = head
        new_head = None
        curr = None

        while temp:
            if map[temp.val] == 1:
                if not new_head:
                    new_head = temp
                else:
                    curr.next = temp
                curr = temp

            temp = temp.next

        if curr:
            curr.next = None
            
        return new_head