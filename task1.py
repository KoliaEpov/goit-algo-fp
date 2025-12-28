def merge_linked_sorted_list(list_first, list_second):
    list_first_value = list_first.head
    list_second_value = list_second.head

    dummy = Node(0)
    tail = dummy

    while list_first_value is not None and list_second_value is not None:
        if list_first_value.data <= list_second_value.data:
            tail.next = list_first_value
            list_first_value = list_first_value.next
        else:
            tail.next = list_second_value
            list_second_value = list_second_value.next
        tail = tail.next

    if list_first_value is not None:
        tail.next = list_first_value
    elif list_second_value is not None:
        tail.next = list_second_value

    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int):
        cur = self.head

        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return

        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next

        if cur is None:
            return

        prev.next = cur.next
        cur = None

    def search_element(self, data: int):
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def reverse_list(self):
        prev = None
        current = self.head

        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next

        self.head = prev

    def insertion_sort(self):
        if self.head is None:
            return

        sorted_head = None
        current = self.head

        while current:
            next_node = current.next
            sorted_head = self._insert_sorted(sorted_head, current)
            current = next_node

        self.head = sorted_head

    def _insert_sorted(self, head, node):
        if head is None or node.data < head.data:
            node.next = head
            return node

        current = head
        while current.next and current.next.data < node.data:
            current = current.next

        node.next = current.next
        current.next = node
        return head

    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next


llist1 = LinkedList()

llist1.insert_at_beginning(5)
llist1.insert_at_beginning(10)
llist1.insert_at_beginning(15)
llist1.insert_at_end(20)
llist1.insert_at_end(25)

# print("Зв'язний список:")
# llist1.print_list()

# llist1.reverse_list()
# print("Зв'язний список reverse:")
# llist1.print_list()
# llist1.insertion_sort()
# llist1.print_list()

llist2 = LinkedList()
llist2.insert_at_beginning(15)
llist2.insert_at_beginning(4)
llist2.insert_at_beginning(0)
llist2.insert_at_end(9)
llist2.insert_at_end(8)

llist1.insertion_sort()
llist2.insertion_sort()

# list 1
print("list 1")
llist1.print_list()
# list 2
print("list 2")
llist2.print_list()
# merged list
print("merged list")
merged_list = merge_linked_sorted_list(llist1, llist2)
merged_list.print_list()
