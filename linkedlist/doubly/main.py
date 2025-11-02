class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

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

    def addlast(self, data):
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
            print("Empty")
            return
        current_node = self.head
        while current_node:
            print(current_node.data)
            current_node = current_node.next

    def insert(self, data, index):
        if index < 0:
            raise ValueError("Index cannot be negative")
        
        new_node = Node(data)
        if index == 0:
            self.addfirst(data)
            return
        
        current = self.head
        cur_index = 0
        while current and cur_index < index:
            current = current.next
            cur_index += 1
        
        if current is None and cur_index < index:
            raise ValueError("Index out of bounds")
        
        if current is None:  # Insert at the end
            self.addlast(data)
        else:
            new_node.prev = current.prev
            new_node.next = current
            current.prev.next = new_node
            current.prev = new_node

    def delete(self, index):
        if self.is_empty():
            raise ValueError("Empty list")
        if index < 0:
            raise ValueError("Index cannot be negative")
        
        if index == 0:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None
            return
        
        current = self.head
        cur_index = 0
        while current and cur_index < index:
            current = current.next
            cur_index += 1
        
        if current is None:
            raise ValueError("Index out of bounds")
        
        if current == self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
        else:
            current.prev.next = current.next
            current.next.prev = current.prev

    def get(self, pos):
        if self.is_empty():
            raise ValueError("Empty list")
        if pos < 0:
            raise ValueError("Position cannot be negative")
        
        cur_node = self.head
        cur_pos = 0
        while cur_node and cur_pos < pos:
            cur_node = cur_node.next
            cur_pos += 1
        
        if cur_node is None:
            raise ValueError("Position out of bounds")
        
        return cur_node
    
    def subList(self, start_pos, end_pos):
        if start_pos < 0 or end_pos < start_pos:
            raise ValueError("Invalid start or end position")
        
        L1 = doublyLList()
        if self.is_empty():
            return L1
        
        current = self.head
        cur_pos = 0
        while current and cur_pos < start_pos:
            current = current.next
            cur_pos += 1
        
        if current is None:
            raise ValueError("Start position out of bounds")
        
        while current and cur_pos < end_pos:
            L1.addlast(current.data)  # Use addlast to maintain order
            current = current.next
            cur_pos += 1
        
        if cur_pos < end_pos:
            raise ValueError("End position out of bounds")
        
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
        current = self.head
        while current:
            L2.addfirst(current.data)  # Add to head to reverse order
            current = current.next
        return L2

# Test code
lls = doublyLList()
lls.addfirst(1)
lls.addfirst(3)
lls.addfirst(6)
lls.addfirst(7)
lls.addfirst(11)
lls.addfirst(23)
lls.addfirst(10)
lls.show()

print("\nSub-list from position 2 to 6:")
l2 = lls.subList(2, 6)
l2.show()
print("\nLength of original list:", lls.len())