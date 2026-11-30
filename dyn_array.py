class DynArray[T]:

    GET_OK = 0
    GET_ERR = 1
    GET_NIL = 2

    REMOVE_OK = 0
    REMOVE_ERR = 1
    REMOVE_NIL = 2

    FIND_OK = 0
    FIND_NOT_FOUND = 1
    FIND_NIL = 2

    INSERT_OK = 0
    INSERT_ERR = 1
    INSERT_NIL = 2

    def __init__(self, capacity: int = 32) -> None:
        """
        Постусловие: создан новый пустой массив ёмкостью max(0, capacity)
        """

        self.__array: list[T | None] = [None] * max(0, capacity)
        self.__count: int = 0
        self.__get_status: int = self.GET_NIL
        self.__remove_status: int = self.REMOVE_NIL
        self.__find_status: int = self.FIND_NIL
        self.__insert_status: int = self.INSERT_NIL

    def append(self, value: T) -> None:
        """
        Команда
        Постусловие:
        1. В конец массива добавлен элемент
        2. Если в результате размер массива превысил текущий размер, произошла реаллокация и capacity массива увеличен
        """
        if self.__count == len(self.__array):
            self.__reallocate()
        self.__array[self.__count] = value
        self.__count += 1

    def insert(self, idx: int, value: T) -> None:
        """
        Команда
        Предусловие:
        1. idx больше нуля
        2. idx меньше или равен текущему количеству элементов в массиве
        Постусловие
        1. В массив на позицию idx добавлен новый элемент со значением value
        2. Все элементы за ним сдвинуты вправо
        3. Если в массиве больше нет места - произошла реаллокация и capacity массива увеличен
        """
        if idx >= 0 and idx <= self.__count:
            if len(self.__array) == self.__count:
                self.__reallocate()
            self.__array[idx + 1 : self.__count + 1] = self.__array[idx : self.__count]
            self.__array[idx] = value
            self.__count += 1
            self.__insert_status = self.INSERT_OK
        else:
            self.__insert_status = self.INSERT_ERR

    def remove(self, idx: int) -> None:
        """
        Команда
        Предусловие: idx не больше количества элементов в массиве и не меньше нуля
        Постусловие: элемент с индексом idx удалён
        """
        if idx >= 0 and idx < self.__count:
            self.__array[idx : self.__count - 1] = self.__array[idx + 1 : self.__count]
            self.__array[self.__count - 1] = None
            self.__count -= 1
            self.__remove_status = self.REMOVE_OK
        else:
            self.__remove_status = self.REMOVE_ERR

    def get(self, idx: int) -> T | None:
        """
        Запрос
        Предусловие: idx не больше количества элементов в массиве и не меньше нуля
        """
        result: T | None = None
        if idx < self.__count and idx >= 0:
            result = self.__array[idx]
            self.__get_status = self.GET_OK
        else:
            result = None
            self.__get_status = self.GET_ERR
        return result

    def find(self, value: T) -> int:
        """
        Запрос
        """
        result: int = -1
        for i in range(self.__count):
            if self.__array[i] == value:
                self.__find_status = self.FIND_OK
                result = i
                break
        else:
            self.__find_status = self.FIND_NOT_FOUND
        return result

    def clear(self) -> None:
        """
        Команда
        Постусловие:
        1. Все элементы удалены из массива
        """
        for i in range(self.__count):
            self.__array[i] = None
        self.__count = 0

    def get_get_status(self) -> int:
        return self.__get_status

    def get_remove_status(self) -> int:
        return self.__remove_status

    def get_find_status(self) -> int:
        return self.__find_status

    def get_insert_status(self) -> int:
        return self.__insert_status

    def size(self) -> int:
        """
        Запрос
        """
        return self.__count

    def capacity(self) -> int:
        """
        Запрос
        """
        return len(self.__array)

    def free(self) -> int:
        """
        Запрос
        """
        return self.capacity() - self.size()

    def __reallocate(self):
        new_size: int = (len(self.__array) * 3) // 2 + 1
        tail_size: int = new_size - len(self.__array)
        self.__array += [None] * tail_size
