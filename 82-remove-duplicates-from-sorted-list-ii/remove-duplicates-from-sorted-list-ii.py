# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):

#Approach 1
        # map = {}
        # temp = head
        # while temp:
        #     if temp.val in map:
        #         map[temp.val] += 1
        #     else:
        #         map[temp.val] = 1

        #     temp = temp.next

        # temp = head
        # new_head = None
        # curr = None

        # while temp:
        #     if map[temp.val] == 1:
        #         if not new_head:
        #             new_head = temp
        #         else:
        #             curr.next = temp
        #         curr = temp

        #     temp = temp.next

        # if curr:
        #     curr.next = None

        # return new_head

#Approach 2

        temp =  head
        prev = None

        while temp:

            if temp.next and temp.val == temp.next.val:

                while temp.next and temp.val == temp.next.val:
                    temp = temp.next

                if not prev:
                    head = temp.next

                else:
                    prev.next = temp.next

            else:
                prev = temp
            
            temp = temp.next

        return head