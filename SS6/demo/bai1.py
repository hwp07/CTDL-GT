
class SalaryList:
    # 1. Hàm khởi tạo
    def __init__(self):
        self._size = 0
        self._capacity = 2
        self._data = [None] * self._capacity

    # 2. Trả về số phần tử hiện có
    def __size__(self):
        return self._size

    # Hàm mở rộng sức chứa
    def _resize(self):
        self._capacity = self._capacity * 2
        new_data = [None] * self._capacity

        for i in range(self._size):
            new_data[i] = self._data[i]

        self._data = new_data

    # 3. Thêm giá trị lương vào vị trí k
    def _insert(self, k, v):
        if k < 0 or k > self._size:
            print("Vi tri khong hop le!")
            return

        # Nếu danh sách đã đầy thì mở rộng
        if self._size == self._capacity:
            self._resize()

        # Dịch các phần tử sang phải
        for i in range(self._size, k, -1):
            self._data[i] = self._data[i - 1]

        self._data[k] = v
        self._size += 1

        print("Them luong thanh cong!")

    # 4. Lấy và xóa phần tử tại vị trí k
    def _pop(self, k=-1):
        if self._size == 0:
            print("Danh sach rong!")
            return None

        # Mặc định lấy phần tử cuối
        if k == -1:
            k = self._size - 1

        if k < 0 or k >= self._size:
            print("Vi tri khong hop le!")
            return None

        value = self._data[k]

        # Dịch các phần tử bên phải sang trái
        for i in range(k, self._size - 1):
            self._data[i] = self._data[i + 1]

        self._size -= 1
        self._data[self._size] = None

        print("Da xoa luong:", value)
        return value

    # 5. Hiển thị danh sách
    def _viewlist(self):
        if self._size == 0:
            print("Danh sach rong!")
            return

        print("Danh sach luong:")
        for i in range(self._size):
            print(f"Vi tri {i}: {self._data[i]}")


# CHUONG TRINH CHINH
salary = SalaryList()

while True:
    print("\n========== QUAN LY LUONG ==========")
    print("1. Them luong")
    print("2. Xoa va lay luong")
    print("3. Xem danh sach luong")
    print("4. Xem so luong phan tu")
    print("0. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        k = int(input("Nhap vi tri can them: "))
        v = float(input("Nhap muc luong: "))
        salary._insert(k, v)

    elif choice == "2":
        k = int(input("Nhap vi tri can xoa (-1 de xoa cuoi): "))
        salary._pop(k)

    elif choice == "3":
        salary._viewlist()

    elif choice == "4":
        print("So phan tu hien co:", salary.__size__())

    elif choice == "0":
        print("Ket thuc chuong trinh!")
        break

    else:
        print("Lua chon khong hop le!")
