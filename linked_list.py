class Node[T]:

    def __init__(self, value: T) -> None:
        self.value: T = value
        self.prev: Node[T] | None = None
        self.next: Node[T] | None = None


class LinkedList[T]:

    # Статус последней операции добавления узла
    ADD_OK: int = 0  # Узел успешно добавлен
    ADD_ERR: int = 1  # Ошибка добавления
    ADD_NIL: int = 2  # Добавление не производилось

    # Статус последней операции перемещения курсора
    MOVE_CURSOR_OK: int = 0  # Курсор успешно перемещён
    MOVE_CURSOR_ERR: int = 1  # Ошибка перемещения
    MOVE_CURSOR_NIL: int = 2  # Перемещение не производилось

    # Статус последеней операции получения элемента
    GET_OK: int = 0  # Успешно
    GET_ERR: int = 1  # Ошибка при получении
    GET_NIL: int = 2  # Получение не производилось

    # Статус последней операции удаления
    DELETE_OK: int = 0  # Успешно
    DELETE_ERR: int = 1  # Ошибка при удалении
    DELETE_NIL: int = 2  # Удаление не производилось

    # Статус последней операции замены элемента
    REPLACE_OK: int = 0  # Успешно
    REPLACE_ERR: int = 1  # Ошибка при замене
    REPLACE_NIL: int = 2  # Замена не производилась

    def __init__(self) -> None:
        self.__head: Node[T] | None = None
        self.__tail: Node[T] | None = None
        self.__current: Node[T] | None = None

        self.__add_status: int = self.ADD_NIL
        self.__move_status: int = self.MOVE_CURSOR_NIL
        self.__get_status: int = self.GET_NIL
        self.__delete_status: int = self.DELETE_NIL
        self.__replace_status: int = self.REPLACE_NIL

    def head(self) -> None:
        """
        Команда
        Постусловие: позиция курсора изменена на первый узел
        """
        if self.__head is not None:
            self.__current = self.__head
            self.__move_status = self.MOVE_CURSOR_OK
        else:
            self.__move_status = self.MOVE_CURSOR_ERR

    def tail(self) -> None:
        """
        Команда
        Постусловие: позиция курсора изменена на последний узел
        """
        if self.__tail is not None:
            self.__current = self.__tail
            self.__move_status = self.MOVE_CURSOR_OK
        else:
            self.__move_status = self.MOVE_CURSOR_ERR

    def right(self) -> None:
        """
        Команда
        Предусловия:
            1. Список не пуст
            2. Курсор не находится на последнем элементе списка
        Постусловие: курсор перемещён на один элемент вправо
        """
        if self.__current is not None and self.__current.next is not None:
            self.__current = self.__current.next
            self.__move_status = self.MOVE_CURSOR_OK
        else:
            self.__move_status = self.MOVE_CURSOR_ERR

    def get(self) -> T | None:
        """
        Запрос
        Предусловия: список не пуст
        """
        if self.__current is not None:
            result = self.__current.value
            self.__get_status = self.GET_OK
        else:
            result = None
            self.__get_status = self.GET_ERR
        return result

    def put_right(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: в список добавлен элемент
        """
        if self.__current is not None:
            tmp: Node[T] | None = self.__current.next
            self.__current.next = Node(value)
            self.__current.next.prev = self.__current.next
            self.__current.next.next = tmp
            self.__current.next.prev = self.__current
            if tmp is not None:
                tmp.prev = self.__current.next
            else:
                self.__tail = self.__current.next
            self.__add_status = self.ADD_OK
        else:
            self.__add_status = self.ADD_ERR

    def put_left(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: в список добавлен узел
        """
        if self.__current is not None:
            tmp: Node[T] | None = self.__current.prev
            self.__current.prev = Node(value)
            self.__current.prev.prev = tmp
            self.__current.prev.next = self.__current
            if tmp is not None:
                tmp.next = self.__current.prev
            else:
                self.__head = self.__current.prev
            self.__add_status = self.ADD_OK
        else:
            self.__add_status = self.ADD_ERR

    def remove(self) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: из списка удалён узел
        """
        if self.__current is not None:
            tmp_prev: Node[T] | None = self.__current.prev
            tmp_next: Node[T] | None = self.__current.next

            if tmp_next is not None:
                self.__current = tmp_next
            elif tmp_prev is not None:
                self.__current = tmp_prev
            else:
                self.__current = None
                self.__head = None
                self.__tail = None

            if tmp_prev is not None:
                tmp_prev.next = tmp_next
            else:
                self.__head = self.__current
            if tmp_next is not None:
                tmp_next.prev = tmp_prev
            else:
                self.__tail = self.__current
            self.__delete_status = self.DELETE_OK
        else:
            self.__delete_status = self.DELETE_ERR

    def clear(self) -> None:
        """
        Команда
        Постусловие: список пуст
        """
        self.__head = None
        self.__tail = None
        self.__current = None
        self.__delete_status = self.DELETE_OK

    def add_to_empty(self, value: T) -> None:
        """
        Команда
        Предусловие: список пуст
        Постусловие: в список добавлен узел
        """
        if self.__current is not None:
            self.__add_status = self.ADD_ERR
        else:
            node = Node(value)
            self.__head = node
            self.__tail = node
            self.__current = node
            self.__add_status = self.ADD_OK

    def add_tail(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: в конец списка добавлен узел, tail изменён
        """
        if self.__tail is not None:
            node = Node(value)
            self.__tail.next = node
            node.prev = self.__tail
            self.__tail = node
            self.__add_status = self.ADD_OK
        else:
            self.__add_status = self.ADD_ERR

    def replace(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: значение текущего узла изменено
        """
        if self.__current is not None:
            self.__current.value = value
            self.__replace_status = self.REPLACE_OK
        else:
            self.__replace_status = self.REPLACE_ERR

    def find(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: курсор перемещён на узел, содержащий определённое значение
        """
        if self.__current is not None:
            current = self.__current.next
            while current is not None:
                if current.value == value:
                    self.__current = current
                    self.__move_status = self.MOVE_CURSOR_OK
                    return
                else:
                    current = current.next
            self.__move_status = self.MOVE_CURSOR_ERR
        else:
            self.__move_status = self.MOVE_CURSOR_ERR

    def remove_all(self, value: T) -> None:
        """
        Команда
        Предусловие: список не пуст
        Постусловие: из списка удалены все узлы с определённым значением
        """
        if self.__head is not None:
            current = self.__head
            while current is not None:
                if current.value == value:
                    tmp_prev: Node[T] | None = current.prev
                    tmp_next: Node[T] | None = current.next
                    if tmp_prev is not None:
                        tmp_prev.next = tmp_next
                    if tmp_next is not None:
                        tmp_next.prev = tmp_prev
                    if current is self.__head:
                        self.__head = tmp_next
                    if current is self.__tail:
                        self.__tail = tmp_prev
                    if current is self.__current:
                        if tmp_next is not None:
                            self.__current = tmp_next
                        else:
                            self.__current = tmp_prev
                current = current.next
            self.__delete_status = self.DELETE_OK
        else:
            self.__delete_status = self.DELETE_ERR

    def is_head(self) -> bool:
        """
        Запрос
        Предусловие: список не пуст
        """
        return self.__current is not None and self.__current is self.__head

    def is_tail(self) -> bool:
        """
        Запрос
        Предусловие: список не пуст
        """
        return self.__current is not None and self.__current is self.__tail

    def is_value(self) -> bool:
        """
        Запрос
        """
        return self.__current is not None

    def get_last_get_status(self) -> int:
        """
        Запрос
        """
        return self.__get_status

    def get_last_move_status(self) -> int:
        """
        Запрос
        """
        return self.__move_status

    def get_last_delete_status(self) -> int:
        """
        Запрос
        """
        return self.__delete_status

    def get_last_add_status(self) -> int:
        """
        Запрос
        """
        return self.__add_status

    def get_last_replace_status(self) -> int:
        """
        Запрос
        """
        return self.__replace_status
