class EmptyError(Exception):
    pass

class ArrayStack:
    def __init__(self, capacity):
        self.top = -1
        self.capacity = capacity
        self.stack = [None] * capacity

    def push(self, item):
        if self.is_full():
            print("stack full")
            return
        self.top += 1
        self.stack[self.top] = item
        
    
    def is_full(self):
        return self.top == self.capacity - 1
    
    def is_empty(self):
        if self.top == -1:
            return True
        else:
            return False
        
    def pop(self):
        if self.is_empty():
            raise EmptyError("Empty stack")

        else:
            remove_e = self.stack[self.top]
            self.stack[self.top] = None
            self.top -= 1

            return remove_e

    def peek(self):
        return self.stack[self.top]
    
    def show(self):
        if self.is_empty():
            print("Empty")
            return
        for e in self.stack:
            print(e, end='/')

        print()

        
        
    

if __name__ == "__main__":
    stack = ArrayStack(5)
    stack.push(2)
    stack.push(3)
    stack.push(4)
    stack.push(5)
    stack.push(6)
    stack.show()
    print(stack.peek())
    stack.show()

