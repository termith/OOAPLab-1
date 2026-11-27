class Node[T]:

    def __init__(self, value: T) -> None:
        self.value: T = value
        self.prev: Node[T] | None = None
        self.next: Node[T] | None = None


class ParentList[T]:

    HEAD_OK = 0
    HEAD_ERR = 1

    TAIL_OK = 0
    TAIL_ERR = 1

    RIGHT_OK = 0
    RIGHT_ERR = 1

    PUT_EMPTY_OK = 0
    PUT_EMPTY_ERR = 1

    PUT_LEFT_OK = 0
    PUT_LEFT_ERR = 1

    PUT_RIGHT_OK = 0
    PUT_RIGHT_ERR = 1

    ADD_TO_EMPTY_OK = 0

    REMOVE_OK = 0
    REMOVE_ERR = 1

    REPLACE_OK = 0
    REPLACE_ERR = 1

    FIND_OK = 0
    FIND_NOT_FOUND = 1
    FIND_ERR = 2

    GET_OK = 0
    GET_ERR = 1

    def __init__(self) -> None:
        """
        Постусловие: создан новый пустой список
        """
        self._head: Node[T] | None = None
        self._tail: Node[T] | None = None
        self._current: Node[T] | None = None

        self._put_left_status: int = self.PUT_LEFT_OK
        self._put_right_status: int = self.PUT_RIGHT_OK
        self._right_status: int = self.RIGHT_OK
        self._get_status: int = self.GET_OK
        self._remove_status: int = self.REMOVE_OK
        self._replace_status: int = self.REPLACE_OK
        self._put_to_empty_status: int = self.PUT_EMPTY_OK
        self._find_status: int = self.FIND_OK
        self._head_status: int = self.HEAD_OK
        self._tail_status: int = self.TAIL_OK

    def head(self) -> None:
        """
        Команда
        Постусловие: позиция курсора изменена на первый узел
        """
        if self._head is not None:
            self._current = self._head
            self._move_status = self.HEAD_OK
        else:
            self._move_status = self.HEAD_ERR

    def tail(self) -> None:
        """
        Команда
        Постусловие: позиция курсора изменена на последний узел
        """
        if self._tail is not None:
            self._current = self._tail
            self._move_status = self.TAIL_OK
        else:
            self._move_status = self.TAIL_ERR

    def right(self) -> None:
        """
        Команда
        Предусловие: справа от текущего элемента есть элемент
        Постусловие: курсор перемещён на один элемент вправо
        """
        if self._current is not None and self._current.next is not None:
            self._current = self._current.next
            self._move_status = self.RIGHT_OK
        else:
            self._move_status = self.RIGHT_ERR

    def get(self) -> T | None:
        """
        Запрос
        Предусловия: список не пуст
        """
        if self._current is not None:
            result = self._current.value
            self._get_status = self.GET_OK
        else:
            result = None
            self._get_status = self.GET_ERR
        return result

    def put_right(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: в список добавлен элемент после текущего
        """
        if self._current is not None:
            tmp: Node[T] | None = self._current.next
            self._current.next = Node(value)
            self._current.next.prev = self._current.next
            self._current.next.next = tmp
            self._current.next.prev = self._current
            if tmp is not None:
                tmp.prev = self._current.next
            else:
                self._tail = self._current.next
            self._add_status = self.PUT_RIGHT_OK
        else:
            self._add_status = self.PUT_RIGHT_ERR

    def put_left(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: в список добавлен элемент перед текущим
        """
        if self._current is not None:
            tmp: Node[T] | None = self._current.prev
            self._current.prev = Node(value)
            self._current.prev.prev = tmp
            self._current.prev.next = self._current
            if tmp is not None:
                tmp.next = self._current.prev
            else:
                self._head = self._current.prev
            self._add_status = self.PUT_LEFT_OK
        else:
            self._add_status = self.PUT_LEFT_ERR

    def remove(self) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие:
            1. Из списка удалён узел текущий узел
            2. Курсор перемещён вправо, если там есть элемент в противном случае - влево
        """
        if self._current is not None:
            tmp_prev: Node[T] | None = self._current.prev
            tmp_next: Node[T] | None = self._current.next

            if tmp_next is not None:
                self._current = tmp_next
            elif tmp_prev is not None:
                self._current = tmp_prev
            else:
                self._current = None
                self._head = None
                self._tail = None

            if tmp_prev is not None:
                tmp_prev.next = tmp_next
            else:
                self._head = self._current
            if tmp_next is not None:
                tmp_next.prev = tmp_prev
            else:
                self._tail = self._current
            self._delete_status = self.REMOVE_OK
        else:
            self._delete_status = self.REMOVE_ERR

    def clear(self) -> None:
        """
        Команда
        Постусловие: список пуст
        """
        self._head = None
        self._tail = None
        self._current = None
        self._delete_status = self.REMOVE_OK

    def add_to_empty(self, value: T) -> None:
        """
        Команда
        Предусловие: список пуст
        Постусловие: в список добавлен узел
        """
        if self._current is not None:
            self._add_status = self.PUT_EMPTY_ERR
        else:
            node = Node(value)
            self._head = node
            self._tail = node
            self._current = node
            self._add_status = self.PUT_EMPTY_OK

    def add_tail(self, value: T) -> None:
        """
        Команда
        Постусловие: в конец списка добавлен узел, tail изменён
        """
        node = Node(value)
        if self._tail is not None:
            self._tail.next = node
            node.prev = self._tail
        self._tail = node
        self._add_status = self.PUT_RIGHT_OK

    def replace(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: значение текущего узла изменено
        """
        if self._current is not None:
            self._current.value = value
            self._replace_status = self.REPLACE_OK
        else:
            self._replace_status = self.REPLACE_ERR

    def find(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: курсор перемещён на узел, содержащий определённое значение
        """
        if self._current is not None:
            current = self._current.next
            while current is not None:
                if current.value == value:
                    self._current = current
                    self._move_status = self.FIND_OK
                    return
                else:
                    current = current.next
            self._move_status = self.FIND_NOT_FOUND
        else:
            self._move_status = self.FIND_ERR

    def remove_all(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: из списка удалены все узлы с определённым значением
        """
        if self._head is not None:
            current = self._head
            while current is not None:
                if current.value == value:
                    tmp_prev: Node[T] | None = current.prev
                    tmp_next: Node[T] | None = current.next
                    if tmp_prev is not None:
                        tmp_prev.next = tmp_next
                    if tmp_next is not None:
                        tmp_next.prev = tmp_prev
                    if current is self._head:
                        self._head = tmp_next
                    if current is self._tail:
                        self._tail = tmp_prev
                    if current is self._current:
                        if tmp_next is not None:
                            self._current = tmp_next
                        else:
                            self._current = tmp_prev
                current = current.next
            self._delete_status = self.REMOVE_OK
        else:
            self._delete_status = self.REMOVE_ERR

    def is_head(self) -> bool:
        """
        Запрос
        Предусловие: список не пуст
        """
        return self._current is not None and self._current is self._head

    def is_tail(self) -> bool:
        """
        Запрос
        Предусловие: список не пуст
        """
        return self._current is not None and self._current is self._tail

    def is_value(self) -> bool:
        """
        Запрос
        """
        return self._current is not None

    def get_last_get_status(self) -> int:
        """
        Запрос
        """
        return self._get_status

    def get_last_move_status(self) -> int:
        """
        Запрос
        """
        return self._move_status

    def get_last_delete_status(self) -> int:
        """
        Запрос
        """
        return self._delete_status

    def get_last_add_status(self) -> int:
        """
        Запрос
        """
        return self._add_status

    def get_last_replace_status(self) -> int:
        """
        Запрос
        """
        return self._replace_status

    def get_head_status(self) -> int:
        return self._head_status

    def get_tail_status(self) -> int:
        return self._tail_status

    def get_right_status(self) -> int:
        return self._right_status

    def get_put_right_status(self) -> int:
        return self._put_right_status

    def get_put_left_status(self) -> int:
        return self._put_left_status

    def get_add_to_empty_status(self) -> int:
        return self._put_to_empty_status

    def get_remove_status(self) -> int:
        return self._remove_status

    def get_replace_status(self) -> int:
        return self._replace_status

    def get_find_status(self) -> int:
        return self._find_status

    def get_get_status(self) -> int:
        return self._get_status


class LinkedList[T](ParentList[T]):
    pass


class TwoWayList[T](ParentList[T]):

    LEFT_OK = 0
    LEFT_ERR = 1

    def __init__(self) -> None:
        super().__init__()
        self._left_status = self.LEFT_OK

    def left(self) -> None:
        """
        Команда
        Предусловия:
            1. Список не пуст
            2. Курсор не находится на последнем элементе списка
        Постусловие: курсор перемещён на один элемент влево
        """
        if self._current is not None and self._current.prev is not None:
            self._current = self._current.prev
            self._left_status = self.LEFT_OK
        else:
            self._left_status = self.LEFT_ERR

    def get_left_status(self) -> int:
        return self._left_status
