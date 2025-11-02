class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
#capacity
class LinkStack():
    def __init__(self):
        self.top = None
        self.size = 0

    def empty(self):
        return self.top is None

    def push(self, data):
        n_node = Node(data)

        if self.empty():
            self.top = n_node
            self.size += 1

        else:
            self.top.prev = n_node
            n_node.next = self.top
            self.top = n_node
            self.size += 1

    def pop(self):
        if self.empty():
            print("Stack empty")
            return
        
        return_value = self.top.data

        self.top = self.top.next
        self.top.prev = None
        self.size -= 1
        return return_value
    
    def peek(self):
        if self.empty():
            print("empty")
            return
        return self.top.data
    def print_stack(self):
        cur = self.top
        while cur is not None:
            print(cur.data, end=" ")
            cur = cur.next



        
