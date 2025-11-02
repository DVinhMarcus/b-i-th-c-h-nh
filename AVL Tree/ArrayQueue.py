class ArrayQueue:
    def __init__(self, capacity = 5):
        self.size = 0
        self.capacity = capacity
        self.queue = [None] * self.capacity
        self.front = -99
        self.back = -99
        # to use the first space of the queue

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size >= self.capacity

    def enqueue(self, item):
        if self.is_empty():
            self.back = 0
            self.front = 0
            self.queue[self.back] = item
            self.size += 1
            return
        #if is empty while f,b in mid of queue 
        #?
        if self.is_full():
            print("Queue is full")
            return
        
        self.back = (self.back + 1) % self.capacity
        # for back circular to beginning 
        self.queue[self.back] = item
        self.size += 1


        
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return
        
        data = self.queue[self.front]

        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return data
    
    def print_queue(self):
        for i in range(self.size-1):
            print(self.queue[i], end=" ")
            




#create method automatic add spaces when queue full 
##purpose: for Binary Tree