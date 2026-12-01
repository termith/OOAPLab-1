class BasicQueue[T]:

    POP_NIL = 0
    POP_OK = 1
    POP_ERR = 2

    GET_NIL = 0
    GET_OK = 1
    GET_ERR = 2

    def __init__(self) -> None:
        """
        Постусловие: создана пустая очередь
        """
        self._pop_status = self.POP_NIL
        self._get_status = self.GET_NIL

        self._container: dict[int, T] = {}
        self._head: int = 0
        self._tail: int = 0

    def pop_head(self) -> None:
        """
        Предусловие: очередь не пуста
        Постусловие: из очереди удалён первый элемент
        """
        if self.size() != 0:
            del self._container[self._head]
            self._head += 1
            self._pop_status = self.POP_OK
        else:
            self._pop_status = self.POP_ERR

    def size(self) -> int:
        return len(self._container)

    def push_tail(self, value: T) -> None:
        """
        Постусловие: в конец очереди добавлен элемент
        """
        self._container[self._tail] = value
        self._tail += 1

    def get_head(self) -> T | None:
        """
        Предусловие: очередь не пуста
        """
        if self.size() != 0:
            result = self._container[self._head]
            self._get_status = self.GET_OK
        else:
            result = None
            self._get_status = self.GET_ERR
        return result

    def clear(self) -> None:
        """
        Постусловие: очередь пуста, статусы установлены в значения по умолчанию
        """
        self._container = {}
        self._head = 0
        self._tail = 0
        self._pop_status = self.POP_NIL
        self._get_status = self.GET_NIL

    def get_pop_status(self) -> int:
        return self._pop_status

    def get_get_status(self) -> int:
        return self._get_status


class Queue[T](BasicQueue[T]): ...


class Deque[T](BasicQueue[T]):

    def pop_tail(self) -> None:
        """
        Предусловие: очередь не пуста
        Постусловие: из очереди удалён последний элемент
        """
        if self.size() != 0:
            self._tail -= 1
            del self._container[self._tail]
            self._pop_status = self.POP_OK
        else:
            self._pop_status = self.POP_ERR

    def push_head(self, value: T) -> None:
        """
        Постусловие: в начало очереди добавлен элемент
        """
        self._head -= 1
        self._container[self._head] = value

    def get_tail(self) -> T | None:
        """
        Предусловие: очередь не пуста
        """
        if self.size() != 0:
            result = self._container[self._tail - 1]
            self._get_status = self.GET_OK
        else:
            result = None
            self._get_status = self.GET_ERR
        return result
