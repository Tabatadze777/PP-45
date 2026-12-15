

# lst = [1, 2, 3, 4, 5]
# print(lst.pop())
# print(lst.pop())
# print(lst.pop())
# print(lst.pop())
# print(lst.pop())
# print(lst.pop())



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def prepend(self, data):
        new_node = Node(data)

        old_head = self.head

        self.head = new_node
        self.head.next = old_head



class Stack:
    def __init__(self):
        self._list = LinkedList()

    def push(self, item):
        self._list.prepend(item)

    def pop(self):
        top = self._list.head.data
        self._list.head = self._list.head.next
        return top

    def peek(self):
        return self._list.head.data


stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.pop())
print(stack.pop())
print(stack.pop())



# Stack -> LIFO(Last In First Out)
# Queue -> FIFO(First In First Out)
