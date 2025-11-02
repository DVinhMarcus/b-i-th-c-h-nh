from Node import Node
from ArrayQueue import ArrayQueue

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        node = Node(key)
        
        if self.root is None:
            self.root = node
            return
        
        cur = self.root
        prev_cur = None
        while cur is not None:
            prev_cur = cur

            if key < cur.key:
                cur = cur.left

            elif key == cur.key:
                print("Value existed")
                return
            
            else:
                cur = cur.right

        if prev_cur.key > key:
            prev_cur.left = node

        else:
            prev_cur.right = node


    def delete(self):
        pass
    def insert_R(self, root, key):
        if root is None:
            root = Node(key)

        elif root.key == key:
            print("Exist")
            return

        else:
            if root.key < key:
                root.right = self.insert_R(root.right, key)

            else:
                root.left = self.insert_R(root.left, key)

        
    def insert_recursive(self, key):
        self.root = self.insert_R(self.root, key)
        
    def BFS(self, root):
        queue = ArrayQueue()
        queue.enqueue(self.root)
        pass
    
    #DFS using stack
    def DFS_pre(self):
        pass

    def DFS_in(self):
        pass

    def DFS_post(self):
        pass
    
    def preOrder(self, p, f):
        if not p:
            return
        self.fvisit(p, f)
        self.preOrder(p.left, f)
        self.preOrder(p.right, f)
    
    def inOrder(self, p, f):
        if not p:
            return
        self.inOrder(p.left, f)
        self.fvisit(p, f)
        self.inOrder(p.right, f)
    
    def postOrder(self, p, f):
        if not p:
            return
        self.postOrder(p.left, f)
        self.postOrder(p.right, f)
        self.fvisit(p, f)



tree = BST()
tree.insert(10)
tree.insert(5)
tree.insert(15)
tree.insert(3)
tree.insert(6)
tree.insert(14)
tree.insert(20)
tree.insert(13)
tree.insert(19)

