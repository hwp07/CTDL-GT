from Employee import Employee, Node

class SingleList:
    def __init__(self):
        self.head = None

    def add_fist(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head = new_node

    def display(self):
        if self.head is None:
            print("Danh sach rong")
            return

        print("Danh sach cac nhan vien: ")
        current = self.head
        while current is not None:
            print(f"Ma nhan vien: {current.value.id} | Ho ten: {current.value.name} | Dia chi: {current.value.address} | Phong ban: {current.value.department}")
            current = current.next

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    def remove(self, id):
        current = self.head
        previous = None

        while current is not None:
            if current.value.id == id:
                if previous is None: # truong hop xoa phan tu dau tien
                    self.head = self.head.next
                    return True

                # previous != None: node can xoa o ben trong (can xo node current)
                previous.next = current.next
                return True
            previous = current
            current = current.next
            

#test
es1 = Employee(1, "Nguyen Van A", "Ha Noi", "IT")
es2 = Employee(2, "Nguyen Van B", "Ha Noi", "IT ")
es3 = Employee(3, "Nguyen Van C", "Ha Noi", "IT")

list = SingleList()

list.add_fist(es1)
list.add_fist(es2)
list.add_fist(es3)

list.display()
