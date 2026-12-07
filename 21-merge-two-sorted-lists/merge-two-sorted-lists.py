# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        if list1 == None and list2 == None:
            return None
        elif list1 == None and list2 != None:
            return list2
        elif list1 != None and list2 == None:
            return list1
        else:
            temp1 = list1
            temp2 = list2
            new_head = None
            curr = None
            while temp1 != None and temp2 != None:
                if temp1.val <= temp2.val:
                    new_node = ListNode(temp1.val)
                    if new_head == None:
                        new_head = new_node
                        curr = new_node
                    else:
                        curr.next = new_node
                        curr = new_node
                    
                    temp1 = temp1.next

                else:
                    new_node = ListNode(temp2.val)
                    if new_head == None:
                        new_head = new_node
                        curr = new_node
                    else:
                        curr.next = new_node
                        curr = new_node
                    
                    temp2 = temp2.next

            if temp1 != None:
                curr.next = temp1
            
            if temp2 != None:
                curr.next = temp2

            return new_head