# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):

# approach 1
        # new_head = None
        # temp = head
        # while temp != None:
        #     new_node = ListNode(temp.val)
        #     new_node.next = new_head
        #     new_head = new_node
        #     temp = temp.next
        
        # temp1 = head
        # temp2 = new_head
        # while temp1 != None:
        #     if temp1.val != temp2.val:
        #         return False
        #     temp1 = temp1.next
        #     temp2 = temp2.next
        # return True

# approach 2

        # arr = []
        # temp = head

        # while temp:
        #     arr.append(temp.val)
        #     temp = temp.next
        
        # start = 0
        # end = len(arr)-1

        # while start < end:
        #     if arr[start] != arr[end]:
        #         return False
        #     start += 1
        #     end -= 1
        
        # return True

# Appproach 3

        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Skip middle node for odd-length lists
        if fast:
            slow = slow.next

        prev = None
        curr = slow

        while curr:
            next_p = curr.next
            curr.next = prev
            prev = curr
            curr = next_p
        
        first = head
        second = prev

        while second:
            if first.val != second.val:
                return False
            first = first.next
            second = second.next
        
        return True