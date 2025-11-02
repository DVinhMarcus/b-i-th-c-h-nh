class ArrayQueue:
    def __init__(self, capacity):
        self.queue = [None] * capacity
        self.capacity = capacity
        self.front = 1
        self.rear = 1

    def is_empty(self):
        return self.front == self.rear

        
    def shift(self):
        old_front = self.front
        self.front = 0
        num_jump = old_front - self.front

        for i in range(old_front, self.rear-1):
            self.queue[i-num_jump] = self.queue[i]

        self.rear = self.rear - old_front
        

    def insert(self, item):
        if self.front != 0 and self.rear :
            if self.rear == len(self.queue) - 1:
                self.shift()
                
            else:
                self.queue[self.rear] = item
                self.rear += 1

        else:
            print("full queue")


    def show(self):
        for i in self.queue:
            print(i, end="|")
        

    def remove(self):
        pass


que = ArrayQueue(7)
que.insert("raj")
que.insert('fran')
que.insert("amir")
que.insert("ken")
que.insert("ken")
que.insert("ken")
que.insert("ken")

que.show()
    

        