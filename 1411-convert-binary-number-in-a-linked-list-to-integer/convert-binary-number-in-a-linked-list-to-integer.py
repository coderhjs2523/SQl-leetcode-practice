# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def getDecimalValue(self, head):

# Approach 1
        # num = []
        # temp = head

        # while temp:
        #     num.append(temp.val)
        #     temp = temp.next

        # num.reverse()
        # ans = 0
        # e = 0

        # for i in num:
        #     ans += i*pow(2,e)
        #     e += 1

        # return ans

# Approach 2
# Binary logic -----> ans = ans * 2 + current _bit

        temp = head
        ans = 0

        while temp:
            ans = ans * 2 + temp.val
            temp = temp.next

        return ans