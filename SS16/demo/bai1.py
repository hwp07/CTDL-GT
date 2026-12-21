class Book:
    def __init__(self, id, name, author, publisher):
        self._id = id
        self._name = name
        self._author = author
        self._publicsher = publisher


class HashFunc:
    def __init__(self, capacity):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def index(self, key):
        value = 0

        for ch in key:
            value = value * 31 + ord(ch)
        return value % self._capacity

    def put_id(self, book: Book):
        bucket = self._buckets[self.index(book._id)]

        for b in bucket:
            if b._id == book._id:
                b = book

        bucket.append(book)
        self._size += 1

    def get_id(self, id):
        bucket = self._buckets[self.index(id)]

        for b in bucket:
            if b._id == id:
                return b
        return None

    def put_name(self, book: Book):
        bucket = self._buckets[self.index(book._name)]

        bucket = self._buckets[self.index(book._id)]
        
        for b in bucket:
            if b._id == book._id:
                b = book

        bucket.append(book)
        self._size += 1

    def get_name(self, name):
        bucket = self._buckets[self.index(name)]

        result = []

        for b in bucket:
            if b._name == name:
                result.append(b)
        return result


b1 = Book("B01", "Lap trinh 1", "Author 1", "Publisher 1")
b2 = Book("B02", "Lap trinh 1", "Author 1", "Publisher 1")
b3 = Book("B03", "Lap trinh 1", "Author 1", "Publisher 1")
b4 = Book("B04", "Lap trinh 1", "Author 1", "Publisher 1")
b5 = Book("B05", "Lap trinh 1", "Author 1", "Publisher 1")


