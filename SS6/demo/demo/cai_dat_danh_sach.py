class MyData:
    def __init__(self, capacity):
        self._size = 0
        self._capacity = capacity
        self._data = [None] * capacity

    def __size__(self):
        return self._size

    def _getitem(self, index):
        if not self._data or self._size==0:
            print("Danh sách rỗng")
        elif index<0 or index>=self._size:
            print(f"Chỉ số {index} nằm ngoài phạm vi của danh sách")
        else:
            return self._data[index]

    def _pop(self, index):
        if not self._data or self._size==0:
                print("Danh sách rỗng")
        elif index<0 or index>=self._size:
                print(f"Chỉ số {index} nằm ngoài phạm vi của danh sách")
        else:
             temp = self._data[index]
             for i in range (index, self._size):
                  self._data[i] = self._data[i+1]
             self._data[self._size-1] = None
             self._size += -1

    def _insert(self, k, item):
         if self._size==self._capacity:
              print("Danh sách đầy")
         else:
              #Phải check vị trí k trước, nếu < 0 hoặc >= _size thì thêm vào cuối
              if k<0 or k>=self._size:
                   self._data[self._size] = item
                   self._size += 1
              else:
                   for i in range(self._size, k, -1):
                        self._data[i] = self._data[i-1]
                   self._data[k] = item
                   self._size += 1 

    def _viewlist(self):
         if self._size==0:
              print("Danh sách rỗng")
         else:
              for i in range (0, self._size):
                   print(self._data[i], " ", end="")
         print()


#Chạy thử
data1 = MyData(5)

print(f"Số phần tử hiện có: {data1.__size__()}")
data1._insert(0, 7)
data1._insert(0, 9)
data1._insert(0, 6)
data1._insert(0, 4)

print("Danh sách hiện tại: ")
data1._viewlist()   # 4 6 9 7

data1._insert(0, 10)
print("Danh sách hiện tại: ")
data1._viewlist()   # 10 4 6 9 7

data1._insert(0, 10)    # DS đầy
print("Danh sách hiện tại: ")
data1._viewlist()   # 10 4 6 9 7