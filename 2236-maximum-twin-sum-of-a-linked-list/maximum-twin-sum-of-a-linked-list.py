# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        
        temp = head
        temp_list = []

        while temp:
            temp_list.append(temp.val)
            temp = temp.next
        
        n = len(temp_list)
        ans = 0

        for i in range(n//2):
            twin_index = n - 1 - i
            ans = max(ans, temp_list[i] + temp_list[twin_index])

        return ans