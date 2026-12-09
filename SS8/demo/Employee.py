class Employee:
    def __init__(self, id, name, address, department):
        self.id = id
        self.name = name
        self.address = address
        self.department = department

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None