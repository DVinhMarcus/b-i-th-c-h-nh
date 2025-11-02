from ArrayQueue import ArrayQueue

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class B_Tree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        newNode = Node(key)
        if self.root == None:
            self.root = newNode

        
        else:
            c_pointer = self.root
            previous = None

            while c_pointer is not None:
                previous = c_pointer

                if newNode.key < c_pointer.key:
                    c_pointer = c_pointer.left

                elif newNode.key == c_pointer.key:
                    raise "Existed"
                
                else:
                    c_pointer = c_pointer.right

            if newNode.key < previous.key:
                previous.left = newNode

            else:
                previous.right = newNode

    def bfs_print(self):
        queue = []
        ls_print = []

        queue.append(self.root)

        cur_level = 0

        while queue:
            ls_print.append([])
            len_q = len(queue)
            
            for _ in range(len_q):
                node = queue.pop(0)

                ls_print[cur_level].append(node.key)
                
                if node.left is not None:
                    queue.append(node.left)

                if node.right is not None:
                    queue.append(node.right)

            cur_level += 1
            
        for _ in ls_print:
            print(_,end="|")


    def remove_module(self, root):
        if root.left is None or root.right is None:
            root = None

        elif root.left is not None and root.right is not None:
            pass
        else:
            if root.left is None:
                root = root.right

            if root.right is None:
                root =root.left


    def remove(self, root, key):
        if root is None:
            raise "Not found"
        
        elif root == key:
            pass

        else:
            if root > key:
                root.left = self.remove(root.left, key)

            elif root < key:
                root.right = self.remove(root.right, key)

        return
        

    def delete(self, key):
        if self.root is None:
            raise "Tree empty"
        
        

         
tree = B_Tree()
tree.insert(10)
tree.insert(5)
tree.insert(15)
tree.insert(3)
tree.insert(6)
tree.insert(14)
tree.insert(20)
tree.insert(13)
tree.insert(19)
tree.bfs_print()

