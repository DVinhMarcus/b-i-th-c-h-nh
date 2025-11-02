from Node import Node

class LList:
    def __init__(self):
        self.head = None
        self.tail = None
#addlast - add ở phía tail
    def append(self, data):#addlast
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
            
    def show(self):
        current = self.head
        while current is not None:
            print(current.data, end='->')
            current = current.next
        print("None")

    def addfirst(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def len(self):
        count = 1
        current_node = self.head
        while current_node is not None:
            count += 1
            current_node = current_node.next
        return count

#insert based on index
    def insert(self, data, index):
        if index < 0 or index > self.len():
            raise IndexError("index out of range")
        
        if index == 0:
            self.addfirst(data)
            return
        if index == self.len() - 1:
            self.append(data)
            return
        
        new_node = Node(data)
        current_index = 0
        current_node = self.head
        prev_node = None
        while current_index < index:
            prev_node = current_node
            current_index += 1
            current_node = current_node.next
        

        prev_node.next = new_node
        new_node.next = current_node


#insert based on object

#get index
    def get(self, index):#using sequential searching
        if self.head is None:
            raise ValueError("Empty list")
        if index < 0 or index > self.len():
            raise IndexError("index out of range")

        current_node = self.head
        current_index = 0
        while current_index < index:
            current_node = current_node.next
            current_index += 1

        return current_node
#output index
    def traverse(self):
        if self.head is None:
            return None
        c_index = 0
        s = self.head

        while s is not None:
            s = s.next
            c_index += 1

        return c_index
    

    def pop(self):
        cur_node = self.head
        while cur_node.next is not self.tail:
            cur_node = cur_node.next

        return_value = self.tail.data
        cur_node.next = None
        self.tail = cur_node

        return return_value

    def remove_first(self):
        next_node = self.head.next
        c_data = self.head.data
        self.head = next_node

        return c_data

#remove given index
    def remove(self, index):
        if self.head is None:
            raise IndexError("Empty list")
        
        elif index < 0 or index > self.len():
            raise IndexError("Index out of range")
        
        elif index == 0:
            return_value = self.remove_first()


        elif index == self.len()-1:
            return_value = self.pop()

        else:
            cur_index = 0
            cur_node = self.head
            prev_node = None

            while cur_index < index:
                prev_node = cur_node
                cur_node = cur_node.next
                cur_index += 1

            return_value = cur_node.data
            prev_node.next = cur_node.next
            cur_node = None

        return return_value

    #remove based on object
        
    def max(self):
        if self.head == None:
            raise IndexError("Empty list")

        elif self.head.next == self.tail :
            return self.head.data
            
        max_node = self.head
        cur_node = self.head.next
        while cur_node is not None:
            if cur_node.data > max_node.data:
                max_node = cur_node

            cur_node = cur_node.next
        
        return max_node
        
    
    def swap(self, i, j):
        if self.head == None:
            raise IndexError("Empty list")
        
        if i < 0 or i > self.len()-1 or j < 0 or j > self.len()-1:
            raise IndexError("Index out of range")

        cur_node = self.head
        i_node = None
        j_node = None
        indx = 0

        while cur_node is not None:
            if indx == i:
                i_node = cur_node
            if indx == j:
                j_node = cur_node

            indx += 1
            cur_node = cur_node.next
        
        i_node.data, j_node.data = j_node.data, i_node.data


    def set(self, index, value):

        cur_node = self.get(index)
        cur_node.data = value


    def reverse(self):
        if self.head is None:
            raise IndexError("Empty list")
        
        data_ls = []
        cur_node = self.head
        while cur_node is not None:
            data_ls.append(cur_node.data)
            cur_node = cur_node.next

        data_ls.reverse()

        cur_node = self.head
        for i in range(len(data_ls)):
            cur_node = self.get(i)
            cur_node.data = data_ls[i]


    def search(self, value):#nếu có 2 giá trị thì sao
        if self.head is None:
            raise IndexError("Empty list")
        
        cur_node = self.head
        cur_index = 0

        while cur_node is not None:
            if cur_node.data == value:
                return cur_index
            cur_index += 1

            cur_node = cur_node.next
            
        return -1


    def merge(self, linklist):
        if self.head is None:
            raise ValueError("list is empty")
        else:
            self.tail.next = linklist.head

#start, end la 1 input


    def sublist(self, start= 0, end= None):#exclude end
        if end is None:
            end = self.len()

        if self.head is None:
            return self
        
        if isinstance(start, int) and isinstance(end, int):
            if start > end :
                raise IndexError("Need Start < End")
            
            
            
            s_node = self.get(start)
            e_node = self.get(end)

            

            # sub_list = Singlelinklist()
            # s_node = self.get(start)
            # e_node = self.get(end)

            # if start == end:
            #     sub_list.append(s_node.data)

            # while s_node is not e_node:
            #     sub_list.append(s_node.data)
            #     s_node = s_node.next

            return sub_list
        else:
            raise ValueError("invalid type")

    #ascending default
    def selection_sort(self):
        current = self.head
        while current is not None:
            min = current
            c1 = current
            while c1 is not None:
                if min.data > c1.data:
                    min = c1
                c1 = c1.next
            current.data,min.data = min.data, current.data

            current = current.next

    def bubble_sort(self):
        current = self.head

        while current is not None:
            sorted = True
            c1 = self.head # cặp xét để swap
            while c1.next is not None:
                if c1.data > c1.next.data:
                    c1.data, c1.next.data = c1.next.data, c1.data
                    sorted = False
                c1 = c1.next

            if sorted == True:#sorted
                break
            current = current.next

    def insertion_sort(self):
        pass
    def quick_sort(self):
        pass
    def merge_sort(self):
        pass
    def heap_sort(self):
        pass
#sort based on data
#ascending
    def sort(self):#using selection sort
        if self.head is None:
            raise IndexError("Empty list")

        data_list = []

        c_node = self.head
        while c_node is not None:
            data_list.append(c_node.data)
            c_node = c_node.next

        data_list.sort()
        c_node = self.head
        for d in data_list:
            c_node.data = d
            c_node = c_node.next



linkedlist = LList()
linkedlist.append(1)
linkedlist.append(30)
linkedlist.append(8)
linkedlist.append(7)
linkedlist.append(22)
linkedlist.append(35)
linkedlist.append(17)
linkedlist.show()
# linkedlist.insert('vinh',2)
# print(linkedlist.get(2).data)
# print(linkedlist.traverse())
# print(linkedlist.remove_first())
# linkedlist.remove(3)
# linkedlist.reverse()
# linkedlist.selection_sort()
linkedlist.bubble_sort()

# s_ls = linkedlist.sublist(2,)
linkedlist.show()
# lss2.show()

lss2 = LList()
lss2.addfirst(1)
lss2.addfirst(3)
lss2.addfirst(6)
lss2.addfirst(7)
lss2.addfirst(11)
lss2.addfirst(23)
lss2.addfirst(10)

# linkedlist.merge(lss2)






