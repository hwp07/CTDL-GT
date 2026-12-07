
class MyData:
    # Hàm khởi tạo
    def __init__(self, capacity):
        self._size = 0
        self._capacity = capacity
        self._data = [None] * capacity

    # Hàm lấy số phần tử hiện có
    def __size__(self):
        return self._size

    # Hàm lấy phần tử ở vị trí index
    def _getitem(self, index):
        if self._size == 0:
            print("Danh sach rong")
        elif index < 0 or index >= self._size:
            print("Chi so khong nam trong danh sach")
        else:
            return self._data[index]

    # Hàm lấy phần tử ở vị trí index và xóa phần tử
    def _pop(self, index):
        if self._size == 0:
            print("Danh sach rong")
        elif index < 0 or index >= self._size:
            print("Chi so khong nam trong danh sach")
        else:
            temp = self._data[index]

            for i in range(index, self._size - 1):
                self._data[i] = self._data[i + 1]

            self._data[self._size - 1] = None
            self._size -= 1

            return temp

    # Hàm thêm phần tử vào danh sách
    def _insert(self, k, item):
        if self._size == self._capacity:
            print("Danh sach day")
        elif k < 0 or k > self._size:
            print("Vi tri khong hop le")
        else:
            for i in range(self._size, k, -1):
                self._data[i] = self._data[i - 1]

            self._data[k] = item
            self._size += 1

    # Hàm hiển thị toàn bộ danh sách
    def _viewList(self):
        if self._size == 0:
            print("Danh sach rong")
        else:
            for i in range(self._size):
                print(self._data[i], end=" ")
            print()


# Chương trình chính
data1 = MyData(5)

print(f"So phan tu hien co: {data1.__size__()}")

data1._insert(0, 8)
data1._insert(0, 1)
data1._insert(0, 6)
data1._insert(0, 3)
data1._insert(0, 2)
data1._insert(0, 5)

print("Danh sach hien tai:")
data1._viewList()
