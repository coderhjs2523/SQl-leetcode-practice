class MyLinkedList(object):

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index):
        if index < 0 or index >= self.size:
            return -1

        temp = self.head

        while temp != None:
            if index == 0:
                return temp.val
            temp = temp.next
            index -= 1
        return -1
        

    def addAtHead(self, val):
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
        

    def addAtTail(self, val):
        new_node = ListNode(val)
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next != None:
                temp = temp.next
            temp.next = new_node
        
        self.size += 1

    def addAtIndex(self, index, val):
        if index < 0 or index > self.size:
            return

        if index == self.size:
            self.addAtTail(val)
            return

        if index == 0:
            self.addAtHead(val)
            return

        temp = self.head

        while index > 1:
            temp = temp.next
            index -= 1

        new_node = ListNode(val)
        new_node.next = temp.next
        temp.next = new_node

        self.size += 1
        

    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return

        if index == 0:
            self.head = self.head.next
            self.size -= 1
            return

        temp = self.head

        for i in range(index - 1):
            temp = temp.next

        temp.next = temp.next.next
        self.size -= 1

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)