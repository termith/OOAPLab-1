from collections.abc import Hashable, Iterator


class HashTable[T: Hashable]:

    ADD_OK = 0
    ADD_ERR = 1
    ADD_NIL = 2

    REMOVE_OK = 0
    REMOVE_ERR = 1
    REMOVE_NIL = 2

    def __init__(self, capacity: int) -> None:
        """
        Предусловие: capacity > 0
        Постусловие: создан экземпляр хэш таблицы ёмкостью capacity
        """
        capacity = max(1, capacity)
        self.__slots: list[T | None] = [None] * capacity
        self.__add_status = self.ADD_NIL
        self.__remove_status = self.REMOVE_NIL
        self.__count = 0

    def __iter__(self) -> Iterator[T]:
        for el in self.__slots:
            if el is not None:
                yield el

    def add(self, value: T) -> None:
        """
        Команда
        Предусловие: capacity - size != 0
        Постусловие: если не произошло коллизии хэша, в таблицу добавлен элемент. В противном случае - таблица не изменилась.
        """
        if self.capacity() - self.size() > 0:
            idx: int = self.__hash_function(value)
            if self.__slots[idx] is None:
                self.__slots[idx] = value
                self.__add_status = self.ADD_OK
                self.__count += 1
            elif self.__slots[idx] == value:
                self.__add_status = self.ADD_OK
            else:
                self.__add_status = self.ADD_ERR
        else:
            self.__add_status = self.ADD_ERR

    def contains(self, value: T) -> bool:
        """
        Запрос
        """
        return self.__slots[self.__hash_function(value)] == value

    def index_of(self, value: T) -> int:
        """
        Запрос
        """
        return self.__hash_function(value)

    def remove(self, value: T) -> None:
        """
        Команда
        Предусловие: таблица не пуста
        Постусловие: из таблицы удалён элемент со значением value, если он там есть
        """
        if self.size() > 0:
            idx = self.__hash_function(value)
            if self.__slots[idx] == value:
                self.__slots[idx] = None
                self.__remove_status = self.REMOVE_OK
                self.__count -= 1
            else:
                self.__remove_status = self.REMOVE_ERR
        else:
            self.__remove_status = self.REMOVE_ERR

    def clear(self) -> None:
        """
        Команда
        Постусловие: таблица очищена от всех значений
        """
        self.__slots = [None] * self.capacity()
        self.__add_status = self.ADD_NIL
        self.__remove_status = self.REMOVE_NIL
        self.__count = 0

    def get_add_status(self) -> int:
        return self.__add_status

    def get_remove_status(self) -> int:
        return self.__remove_status

    def capacity(self) -> int:
        return len(self.__slots)

    def size(self) -> int:
        return self.__count

    @staticmethod
    def hash_function_name() -> str:
        return "My very best unbreakable hash"

    def __hash_function(self, value: T) -> int:
        return hash(value) % self.capacity()
