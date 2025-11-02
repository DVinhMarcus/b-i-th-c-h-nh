class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class LinkQueue():
    def __init__(self):
        self.front = None
        self.back = None
        self.size = 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.front == None:
            self.front = self.back = new_node 
            self.size += 1


        else:
            self.back.next = new_node
            new_node.prev = self.back
            self.back = new_node
            self.size += 1


    def dequeue(self):
        if self.back == None:
            print("empty")
            return

        if self.size == 1:
            data = self.front.data
            self.front = None
            self.back = None
            self.size = 0
            return data

        data = self.front.data
        self.front = self.front.next
        self.front.prev = None
        self.size -= 1

    def print_queue(self):
        current = self.front

        while current is not None:
            print(current.data, "->")
            current = current.next


        