# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):

# Approach 1
        # check = set()
        # temp = head

        # while temp != None:
        #     if temp in check:
        #         return temp
        #     check.add(temp)
        #     temp = temp.next
        # return None

# Approach 2
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                temp = head
                while temp != slow:
                    temp = temp.next
                    slow = slow.next
                return temp
        
        return None