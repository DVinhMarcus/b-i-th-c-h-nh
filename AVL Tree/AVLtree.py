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
        return self.height(node.left) - self.height(node.right) if node else 0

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

    # insert recursive and self-balancing
    # 2 stop cases: to the top and the appropriate location     
    def insert(self, root, key):
        if root is None:
            return Node(key)
        # 2 cases: empty tree and normal insertion all perform same action
        else:
            if key > root.key:
                root.right = self.insert(root.right, key)
            # after the insertion at the bottom node, climbing back represented by the above, like the action of assigning new subtree for right (or left) of the node
            # this action of assigning are the way back to the upper circumstance and re-assigning the left/right of above node
            elif key < root.key:
                root.left = self.insert(root.left, key)
                #need the return bottom to assign to the upper node
            else:
                return root

            # update height of each root of subtree
            root.height = 1 + max(self.height(root.left), self.height(root.right))

            balance = self.get_balance(root)

            # check Left Left
            if balance > 1 and key < root.left.key:
                return self.rotate_right(root)
                # cập nhật lại từng node cho cây

            # check Right Right
            if balance < -1 and key > root.right.key:
                return self.rotate_left(root)

            # check Left Right
            if balance > 1 and key > root.left.key:
                root.left = self.rotate_left(root.left)
                return self.rotate_right(root)
                # 2nd base case: after rotation  

            # check Right Left
            if balance < -1 and key < root.right.key:
                root.right = self.rotate_right(root.right)
                return self.rotate_left(root)

            return root
    def inserting(self, key):
        # phải gán lại root sau khi insert
        self.root = self.insert(self.root, key)

    def del_student(self, root, student):
        #not found
        if not root:
            raise Exception('student not found')
        elif student.student_id < root.key.student_id:
            root.left_child = self.del_student(root.left_child, student)
        elif student.student_id > root.key.student_id:
            root.right_child = self.del_student(root.right_child, student)
        #found
        else:
            #chỉ có 1 node con hoặc 0 node con
            if root.left_child is None and root.right_child is None:
                return None
           
            if root.left_child is None:
                return root.right
           
            if root.right_child is None:
                return root.left
           #ultility: get_min_node()
            if root.left_child is not None and root.right_child is not None:
                min_right_child = self.get_min_node(root.right)
                root.key = min_right_child.key


                root.right_child = self.del_student(root.right_child, min_right_child.key)
           
        # Cân bằng lại
       
        root.height = 1 + max(self.height(root.left), self.height(root.right))
        # Bước check balance
        balance = self.get_balance(root)


        # check Left Left
        if balance > 1 and student < root.left.key:
            return self.rotate_right(root)
            # cập nhật lại từng node cho cây


        # check Right Right
        if balance < -1 and student > root.right.key:
            return self.rotate_left(root)


        # check Left Right
        if balance > 1 and student > root.left.key:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)
            # 2nd base case: after rotation  


        # check Right Left
        if balance < -1 and student < root.right.key:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)




        return root


    def get_min_node(self, node):
        current = node
        while node.left_child:
            current = current.left_child


        return current
    
    def real_delete_student(self, root, student):
        if self.root is None:
            raise Exception('tree empty')
        else:
            self.del_student(root, student)