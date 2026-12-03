from hash_table import HashTable


class NativeDict[T]:

    GET_OK = 0
    GET_ERR = 1
    GET_NIL = 2

    ADD_OK = 0
    ADD_ERR = 1
    ADD_NIL = 2

    REMOVE_OK = 0
    REMOVE_ERR = 1
    REMOVE_NIL = 2

    def __init__(self) -> None:
        """
        Создаёт новый словарь размером 32 элемента
        """
        self.__keys: HashTable[str] = HashTable(32)
        self.__values: list[T | None] = [None] * self.__keys.capacity()
        self.__get_status: int = self.GET_NIL
        self.__add_status: int = self.ADD_NIL
        self.__remove_status: int = self.REMOVE_NIL

    def get(self, key: str) -> T | None:
        """
        Запрос
        """
        if self.__keys.contains(key):
            idx = self.__keys.index_of(key)
            result = self.__values[idx]
            self.__get_status = self.GET_OK
        else:
            result = None
            self.__get_status = self.GET_ERR
        return result

    def add(self, key: str, value: T) -> None:
        """
        Команда
        Предусловие: в хэш-таблице ключей есть свободное место
        Постусловие: в словарь добавлена пара key, value
        """
        self.__keys.add(key)
        if self.__keys.get_add_status() != self.__keys.ADD_ERR:
            idx = self.__keys.index_of(key)
            self.__values[idx] = value
            self.__add_status = self.ADD_OK
        else:
            self.__add_status = self.ADD_ERR

    def remove(self, key: str) -> None:
        """
        Команда
        Предусловие: в словаре есть искомый ключ
        Постусловие: пара ключ/значение удалены из словаря
        """
        if self.__keys.contains(key):
            idx = self.__keys.index_of(key)
            self.__keys.remove(key)
            self.__values[idx] = None
            self.__remove_status = self.REMOVE_OK
        else:
            self.__remove_status = self.REMOVE_ERR

    def clear(self) -> None:
        """
        Команда
        Постусловие: словарь пуст
        """
        self.__keys.clear()
        self.__values = [None] * self.__keys.capacity()

    def size(self) -> int:
        return self.__keys.size()

    def get_get_status(self):
        return self.__get_status

    def get_add_status(self):
        return self.__add_status

    def get_remove_status(self):
        return self.__remove_status
