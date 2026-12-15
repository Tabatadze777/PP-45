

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

    def append(self, data):
        new_node = Node(data)

        if self.empty():
            self.head = new_node

        else:
            current_node = self.head

            while current_node.next:
                current_node = current_node.next

            current_node.next = new_node

        self._size += 1

    def prepend(self, data):
        new_node = Node(data)

        old_head = self.head

        self.head = new_node
        self.head.next = old_head


    def display(self):
        current_node = self.head

        while current_node:
            print(f'{current_node.data}', end=' -> ')
            current_node = current_node.next





linked_list = LinkedList()
linked_list.append('Helloo-1')
linked_list.append('Helloo-2')
linked_list.append('Helloo-3')
linked_list.prepend('inserted_data')
linked_list.append('Helloo-4')
linked_list.prepend('inserted 2')
linked_list.append('Helloo-5')
print(f'Linked List Empty: {linked_list.empty()}')
print(f'Linked List Size: {linked_list.size()}')
linked_list.display()

