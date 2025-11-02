class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVL:
    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        return self.height(node.right) - self.height(node.left) if node else 0

    def rotate_left(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def rotate_right(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))

        return x

    #insert recursive and self-balancing
    #2 stop cases: to the top and the appropriate location     
    def insert(self, root, key):
        if root is None:
            return Node(key)
        #2 cases: empty tree and normal insertion all perform same action
        else:
            if key > root.key:
                root.right = self.insert(root.right, key)
            #after the insertion at the bottom node, climbing back represented by the above, like the action of assigning new subtree for right (or left) of the node
            #this action of assigning are the way back to the upper circumstance and re-assigning the left/right of above node
            elif key < root.key:
                root.left = self.insert(root.left, key)

            else:
                return root
            
            #update height of each root of subtree
            root.height = 1 + max(self.height(root.left), self.height(root.right))
            
            #check Left left
            if self.get_balance(root) < -1 and root.left.key > key:
                return self.rotate_right(root)
                #cập nhật lại từng node cho cây

            #check right right
            if self.get_balance(root) > 1 and root.right.key < key:
                return self.rotate_left(root)

            #check left right
            if self.get_balance(root) < -1 and root.right.key < key:
                root.left = self.rotate_left(root.left)
                return self.rotate_right(root)
                #2nd base case: after rotation  
            #check right left
            if self.get_balance(root) > 1 and root.left.key > key:
                root.right = self.rotate_right(root.right)
                return self.rotate_left(root)
            
            return root

    
    def inserting(self, key):
        if self.root is None:
            self.root = Node(key)

        else:
            self.insert(self.root, key)

def is_avl(root):
    def check(node):
        if not node:
            return True, 0, float('inf'), float('-inf')  # (is_avl, height, min, max)

        left_ok, left_h, left_min, left_max = check(node.left)
        right_ok, right_h, right_min, right_max = check(node.right)

        # Điều kiện BST
        is_bst = left_max < node.key < right_min

        # Balance factor
        balance = abs(left_h - right_h) <= 1

        # Tổng hợp điều kiện
        is_current_ok = left_ok and right_ok and is_bst and balance

        height = 1 + max(left_h, right_h)
        min_val = min(left_min, node.key)
        max_val = max(right_max, node.key)

        return is_current_ok, height, min_val, max_val

    valid, _, _, _ = check(root)
    return valid


avl = AVL()
avl.inserting(57)
avl.inserting(12)
avl.inserting(84)
avl.inserting(39)
avl.inserting(20)

if is_avl(avl.root):
    print("Cây là AVL.")
else:
    print("Cây KHÔNG phải AVL.")

