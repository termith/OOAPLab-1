class BoundedStack[T]:

    # Статусы запросов
    POP_NIL = 0
    POP_OK = 1
    POP_ERR = 2

    PEEK_NIL = 0
    PEEK_OK = 1
    PEEK_ERR = 2

    PUSH_NIL = 0
    PUSH_OK = 1
    PUSH_ERR = 2

    # Конструктор
    def __init__(self, max_size: int = 32):
        """
        Предусловие: max_size не меньше 0
        Постусловие: создан новый пустой стек, максимальная вместимость которого ограничена max_size
        """
        if max_size < 0:
            max_size = 0
        
        self.__peek_status = self.PEEK_NIL
        self.__pop_status = self.POP_NIL
        self.__push_status = self.PUSH_NIL
        self.__stack: list[T] = []
        self.__max_size = max_size

    def pop(self) -> None:
        """
        Предусловие: стек не пуст
        Постусовие: удалён последний добавленный элемент
        """
        if self.size() > 0:
            self.__stack.pop()
            self.__pop_status = self.POP_OK
        else:
            self.__pop_status = self.POP_ERR

    def peek(self) -> T | None:
        """
        Предусловие: стек не пуст
        """
        if self.size() > 0:
            result = self.__stack[-1]
            self.__peek_status = self.PEEK_OK
        else:
            result = None
            self.__peek_status = self.PEEK_ERR
        return result

    def push(self, element: T) -> None:
        """
        Предусловие: текущий размер стека меньше max_size
        Постусовие: в стек добавлен элемент
        """
        if self.capacity() > 0:
            self.__stack.append(element)
            self.__push_status = self.PUSH_OK
        else:
            self.__push_status = self.PUSH_ERR

    def clear(self) -> None:
        """
        Постусловие: из стека удалены все элементы
        """
        self.__stack = list()
        self.__pop_status = self.POP_NIL
        self.__peek_status = self.PEEK_NIL
        self.__push_status = self.PUSH_NIL

    def size(self) -> int:
        return len(self.__stack)

    def capacity(self) -> int:
        return self.__max_size - self.size()

    def get_pop_status(self) -> int:
        return self.__pop_status

    def get_peek_status(self) -> int:
        return self.__peek_status

    def get_push_status(self) -> int:
        return self.__push_status
