class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_end(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next_node = node
            self.tail = node
        self._size += 1


    def remove_from_beginning(self):
        if self.head is None:
            return None
        value = self.head.value
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def remove_from_end(self):
        if self.head is None:
            return None
        if self.head is self.tail:
            value = self.head.value
            self.head = self.tail = None
            self._size -= 1
            return value

        current = self.head
        while current.next_node is not self.tail:
            current = current.next_node

        value = self.tail.value
        current.next_node = None
        self.tail = current
        self._size -= 1
        return value

    def add_at_beginning(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next_node = self.head
            self.head = node
        self._size += 1

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next_node
        return result

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def count_elements(self):
        return self._size

    def remove_value(self, value):
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next_node
                else:
                    previous.next_node = current.next_node
                if current is self.tail:
                    self.tail = previous
                self._size -= 1
                return current.value
            previous = current
            current = current.next_node
        return None

class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next_node = self.head
            self.head.previous_node = node
            self.head = node
        self._size += 1

    def add_at_end(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next_node = node
            node.previous_node = self.tail
            self.tail = node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        value = self.head.value
        if self.head is self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = None
        self._size -= 1
        return value

    def remove_from_end(self):
        if self.tail is None:
            return None
        value = self.tail.value
        if self.head is self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = None
        self._size -= 1
        return value

    def remove_value(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                if current is self.head:
                    return self.remove_from_beginning()
                if current is self.tail:
                    return self.remove_from_end()
                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node
                self._size -= 1
                return current.value
            current = current.next_node
        return None

    def to_list_reverse(self):
        result = []
        current = self.tail
        while current is not None:
            result.append(current.value)
            current = current.previous_node
        return result

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        if self.head is None:
            return None
        value = self.head.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
        self._size -= 1
        return value

    def remove_from_end(self):
        if self.head is None:
            return None
        if self.head == self.tail:
            value = self.head.value
            self.head = self.tail = None
            self._size -= 1
            return value

        current = self.head
        while current.next_node != self.tail:
            current = current.next_node

        value = self.tail.value
        self.tail = current
        self.tail.next_node = self.head
        self._size -= 1
        return value

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()

        current = self.head
        for _ in range(self._size - 1):
            if current.next_node.value == value:
                removed = current.next_node
                if removed == self.tail:
                    return self.remove_from_end()
                current.next_node = removed.next_node
                self._size -= 1
                return removed.value
            current = current.next_node
        return None

    def find(self, value):
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        for _ in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result

class CircularDoublyLinkedList(DoublyLinkedList):
    def _link_ends(self):
        if self.head is not None and self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail

    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self._link_ends()

    def add_at_end(self, value):
        super().add_at_end(value)
        self._link_ends()

    def remove_from_beginning(self):
        value = super().remove_from_beginning()
        self._link_ends()
        return value

    def remove_from_end(self):
        value = super().remove_from_end()
        self._link_ends()
        return value

    def remove_value(self, value):
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                if current == self.head:
                    return self.remove_from_beginning()
                if current == self.tail:
                    return self.remove_from_end()
                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node
                self._size -= 1
                return current.value
            current = current.next_node
        return None

    def find(self, value):
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        for _ in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result

    def to_list_reverse(self):
        result = []
        current = self.tail
        for _ in range(self._size):
            result.append(current.value)
            current = current.previous_node
        return result

class QueueFIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def enqueue(self, value: int):
        self._list.add_at_end(value)

    def dequeue(self):
        return self._list.remove_from_beginning()

    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value

    def to_list(self):
        return self._list.to_list()

    def count_elements(self):
        return self._list.count_elements()


class StackLIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def push(self, value: int):
        self._list.add_at_beginning(value)

    def pop(self):
        return self._list.remove_from_beginning()

    def to_list(self):
        return self._list.to_list()

    def count_elements(self):
        return self._list.count_elements()

if __name__ == "__main__":
    lst = SinglyLinkedList()
    lst.add_at_end(4)
    lst.add_at_end(9)
    lst.add_at_beginning(1)
    print(lst.to_list())
    print(lst.find(9).value)
    print(lst.find(99))
    print(lst.count_elements())