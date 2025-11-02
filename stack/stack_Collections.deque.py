
class EmptyError(Exception):
    pass

class Stackarray:
    def __init__(self):
        self.stack = []


    def __len__(self):
        return len(self.stack)
        

    def is_empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False
        

    def push(self, e):
        self.stack.append(e)

    def pop(self):
        if self.is_empty():
            raise EmptyError("Empty stack")

        else:
            remove_e = self.stack.pop()
            return remove_e
    
    def show(self):
        if self.is_empty():
            print("Stack empty", end=(""))

        for i in self.stack:
            print(i, end="|")
        print()

    def top(self):
        return self.stack[-1]
    

stack = Stackarray()

stack.show()
print(len(stack))
print(stack.is_empty())