class MonHoc:
    def __init__(self, ma, ten, hoc_ky, thoi_luong):
        self.ma = ma
        self.ten = ten
        self.hoc_ky = hoc_ky
        self.thoi_luong = thoi_luong

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class List:
    def __init__(self):
        self.head = None

    def add_first(self, mon_hoc):
        node = Node(mon_hoc)
        node.next = self.head
        self.head = node

    def add_last(self, mon_hoc):
        node = Node(mon_hoc)

        if self.head is None:
            self.head = node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = node

    def add_middle(self, mon_hoc, vi_tri):
        if vi_tri < 0:
            print("Vị trí không hợp lệ!")
            return

        if vi_tri == 0:
            self.add_first(mon_hoc)
            return

        current = self.head
        index = 0

        while current is not None and index < vi_tri - 1:
            current = current.next
            index += 1

        if current is None:
            print("Vị trí vượt quá danh sách!")
            return

        node = Node(mon_hoc)
        node.next = current.next
        current.next = node


    def display(self):
        if self.head is None:
            print("Danh sách môn học trống!")
            return

        current = self.head

        while current is not None:
            mh = current.data

            print("Mã môn học:", mh.ma)
            print("Tên môn:", mh.ten)
            print("Học kỳ:", mh.hoc_ky)
            print("Thời lượng:", mh.thoi_luong, "giờ")
            current = current.next

    def search(self, ma):
        current = self.head

        while current is not None:
            if current.data.ma == ma:
                return current.data

            current = current.next

        return None

    def delete(self, ma):
        if self.head is None:
            print("Danh sách môn học trống!")
            return

        if self.head.data.ma == ma:
            self.head = self.head.next
            print("Đã xóa môn học!")
            return

        current = self.head

        while current.next is not None:
            if current.next.data.ma == ma:
                current.next = current.next.next
                print("Đã xóa môn học!")
                return

            current = current.next

        print("Không tìm thấy môn học!")

lst = List()

lst.add_first(MonHoc(1, "Toán", 2, 90))
lst.add_first(MonHoc(2, "Văn", 1, 90))
lst.add_first(MonHoc(3, "Anh", 3, 90))
lst.add_first(MonHoc(4, "Lý", 5, 90))

# print("Danh sách: ")
# lst.display()

# print("Xóa node đầu: ")
# lst.delete(1)
# lst.display()

# print("Xóa node giữa: ")
# lst.delete(3)
# lst.display()

# print("Xóa node cuối: ")
# lst.delete(5)

print("Tìm kiếm môn có mã 1")
result = lst.search(1)
print(f"{result.ma} | {result.ten} | {result.hoc_ky} | {result.thoi_luong}")


