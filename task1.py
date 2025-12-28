class Node:
    def __init__(self, data=None):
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
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # --- Функції для Завдання 1 ---

    def reverse(self):
        """
        Реверсує однозв'язний список, змінюючи посилання між вузлами.
        """
        prev = None
        current = self.head
        while current:
            next_node = current.next  # Зберігаємо посилання на наступний вузол
            current.next = prev       # Змінюємо посилання поточного вузла на попередній
            prev = current            # Переміщуємо вказівник prev на поточний вузол
            current = next_node       # Переходимо до наступного вузла
        self.head = prev              # Оновлюємо голову списку

    def sort(self):
        """
        Сортує однозв'язний список (сортування вставками).
        """
        if self.head is None or self.head.next is None:
            return

        sorted_head = None
        current = self.head
        while current:
            next_node = current.next
            # Вставляємо поточний вузол у відсортовану частину списку
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
        self.head = sorted_head

    def _sorted_insert(self, head, new_node):
        """
        Допоміжна функція для вставки вузла у відсортований список.
        """
        # Якщо список порожній або новий вузол менший за голову
        if head is None or head.data >= new_node.data:
            new_node.next = head
            return new_node
        else:
            # Шукаємо місце для вставки
            current = head
            while current.next and current.next.data < new_node.data:
                current = current.next
            new_node.next = current.next
            current.next = new_node
            return head

def merge_sorted_lists(list1, list2):
    """
    Об'єднує два відсортовані однозв'язні списки в один відсортований список.
    """
    dummy = Node()  # Тимчасовий вузол для спрощення логіки
    tail = dummy
    l1 = list1.head
    l2 = list2.head

    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    # Додаємо залишок списку, якщо один з них закінчився
    if l1:
        tail.next = l1
    elif l2:
        tail.next = l2

    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

if __name__ == "__main__":
    # Тестування
    ll1 = LinkedList()
    ll1.insert_at_end(3)
    ll1.insert_at_end(1)
    ll1.insert_at_end(5)
    print("Список 1:")
    ll1.print_list()

    print("Реверс списку 1:")
    ll1.reverse()
    ll1.print_list()

    print("Сортування списку 1:")
    ll1.sort()
    ll1.print_list()

    ll2 = LinkedList()
    ll2.insert_at_end(4)
    ll2.insert_at_end(2)
    ll2.insert_at_end(6)
    print("Список 2:")
    ll2.print_list()

    print("Сортування списку 2:")
    ll2.sort()
    ll2.print_list()

    print("Об'єднання відсортованих списків 1 та 2:")
    merged_ll = merge_sorted_lists(ll1, ll2)
    merged_ll.print_list()
