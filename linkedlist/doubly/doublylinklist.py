from d_Node import Node

class doublyLList:
    def __init__(self):
        self.head = None
        self.tail = None
        
    def is_empty(self):
            return self.head is None
    
    def addfirst(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def addlast(self):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node

        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node


    def show(self):
        if self.is_empty():
            print("List Empty")
            return
        
        current_node = self.head
        while(current_node):
            print(current_node.data)
            current_node = current_node.next

    def insert(self, data, index):
        new_node = Node(data)

        if self.is_empty():
            self.addlast(data)

        if index < 0 or index > self.len()-1:
            print("Out of range")
            return
        
        else:
            cur_index = 0
            cur_node = self.head
            prev_node = self.head.prev

            while cur_index < index:
                prev_node = cur_node
                cur_node = cur_node.next
                cur_index += 1

            prev_node.next = new_node
            new_node.prev = prev_node

            new_node.next = cur_node
            cur_node.prev = new_node

    
    def first_delete(self):
        if self.is_empty():
            print("List Empty")
            return
        if self.len() == 1:
            self.head = None
            self.tail = None
        
        else:
            c = self.head.next 
            c.prev = None
            self.head.next = None
            self.head = c

    def last_delete(self):
        if self.is_empty():
            print("List Empty")
            return
        if self.len() == 1:
            self.head = None
            self.tail = None

        else:
            c = self.tail.prev
            c.next = None
            self.tail.prev = None
            self.tail = c


    def deleta_all(self):
        pass 

    def delete(self, index):
        if self.is_empty():
            print("List Empty")
            return

        if index < 0 or index > self.len()-1:
            print("Index out of bound")
            return
        
        #Delete head,#case: 1 node
        if index == 0:
            self.first_delete()
            return

        #delete tail
        if index == self.len()-1:
            self.last_delete()
            return

        #del middle node
        cur_index = 0
        cur_node = self.head
        while cur_index < index:
            cur_node = cur_node.next
            cur_index += 1
        
        
        # prev_node.next = follow_node
        # follow_node.prev = prev_node
        # cur_node = None
        ##đây là biến cur_node trỏ đến giá trị None, không tác động gì đến llist
        
        #unlinked the node
        cur_node.next.prev = cur_node.prev
        cur_node.prev.next = cur_node.next


    def get(self, pos):
        if self.is_empty():
            print("List Empty")
            return
        
        cur_node = self.head
        cur_pos = 0

        while cur_pos < pos:
            cur_node = cur_node.next
            cur_pos += 1

        return cur_node
    
    def subList(self, start_pos, end_pos):
        L1 = doublyLList()

        while start_pos != end_pos:
            L1.addfirst(self.get(start_pos).data)
            start_pos += 1

        return L1
    
    def len(self):
        count = 0
        c_node = self.head
        while c_node is not None:
            count += 1
            c_node = c_node.next

        return count

    def reverse(self):
        L2 = doublyLList()
        index = 0 
        
        pass
    

lls = doublyLList()
lls.addfirst(1)
lls.addfirst(3)
lls.addfirst(6)
lls.addfirst(7)
lls.addfirst(11)
lls.addfirst(23)
lls.addfirst(10)
lls.show()

l2 = lls.subList(2, 6)
l2.show()
print(lls.len())
