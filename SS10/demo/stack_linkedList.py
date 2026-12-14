class Student:
    def __init__(self, id, name, address):
        self.id = id
        self.name = name
        self.address = address

class Node:
    def __init__(self, data: Student):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0
        self.tail = None

    def push_first(self, data):
        new_node = None(data)
        self.head