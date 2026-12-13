# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def mergeTwoLists(self, list1, list2):

# approach 1
        # if list1 == None:
        #     return list2
        # if list2 == None:
        #     return list1

        # temp1 = list1
        # temp2 = list2

        # new_head = None
        # curr = None

        # while temp1 != None and temp2 != None:

        #     if temp1.val <= temp2.val:
        #         new_node = ListNode(temp1.val)
        #         temp1 = temp1.next
        #     else:
        #         new_node = ListNode(temp2.val)
        #         temp2 = temp2.next

        #     if new_head == None:
        #         new_head = new_node
        #         curr = new_node
        #     else:
        #         curr.next = new_node
        #         curr = new_node

        # if temp1 != None:
        #     curr.next = temp1

        # if temp2 != None:
        #     curr.next = temp2

        # return new_head

# Approach 2

        if list1 == None:
            return list2
        if list2 == None:
            return list1

        temp1 = list1
        temp2 = list2
        new_head = None
        curr = None

        while temp1 and temp2:
            if temp1.val <= temp2.val:
                if new_head == None:
                    new_head = temp1
                else:
                    curr.next = temp1
                curr = temp1
                temp1 = temp1.next
            else:
                if new_head == None:
                    new_head = temp2
                else:
                    curr.next = temp2
                curr = temp2
                temp2 = temp2.next
                
        if temp1:
            curr.next = temp1
        if temp2:
            curr.next = temp2

        return new_head