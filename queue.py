class Queue[T]:

    POP_NIL = 0
    POP_OK = 1
    POP_ERR = 2

    PEEK_NIL = 0
    PEEK_OK = 1
    PEEK_ERR = 2

    def __init__(self) -> None:
        """
        Постусловие: создана пустая очередь
        """
        self.__pop_status = self.POP_NIL
        self.__peek_status = self.PEEK_NIL

        self.__container: dict[int, T] = {}
        self.__tail: int = 0
        self.__head: int = 0

    def pop(self) -> None:
        """
        Предусловие: очередь не пуста
        Постусловие: из очереди удалён первый элемент
        """
        if len(self.__container) != 0:
            del self.__container[self.__tail]
            self.__tail += 1
            self.__pop_status = self.POP_OK
        else:
            self.__pop_status = self.POP_ERR

    def push(self, value: T) -> None:
        """
        Постусловие: в конец очереди добавлен элемент
        """
        self.__container[self.__head] = value
        self.__head += 1

    def peek(self) -> T | None:
        """
        Предусловие: очередь не пуста
        """
        if len(self.__container) != 0:
            result = self.__container[self.__tail]
            self.__peek_status = self.PEEK_OK
        else:
            result = None
            self.__peek_status = self.PEEK_ERR
        return result

    def clear(self) -> None:
        """
        Постусловие: список пуст, статусы установлены в значения по умолчанию
        """
        self.__container = {}
        self.__tail = 0
        self.__head = 0
        self.__pop_status = self.POP_NIL
        self.__peek_status = self.PEEK_NIL

    def get_pop_status(self) -> int:
        return self.__pop_status

    def get_peek_status(self) -> int:
        return self.__peek_status
