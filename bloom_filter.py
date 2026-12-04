import hashlib
from collections.abc import Buffer


class BoomFilter[T: Buffer]:

    def __init__(self) -> None:
        self.__storage = 0x0000
        self.__hash_functions = {hashlib.md5, hashlib.sha1}

    def add(self, value: T) -> None:
        """
        Команда
        Постусловие: в фильтр добавлен новый элемент
        """
        for f in self.__hash_functions:
            idx: int = int(f(value).hexdigest(), 16) % 32
            self.__storage |= 1 << idx

    def remove(self, value: T) -> None:
        """
        Команда
        Предусловие: элемент есть в фильтре
        Постусловие: элемент удалён из фильтра
        """
        for f in self.__hash_functions:
            idx: int = int(f(value).hexdigest(), 16) % 32
            self.__storage &= ~(1 << idx)

    def contains(self, value: T) -> bool:
        """
        Запрос
        """
        result = True
        for f in self.__hash_functions:
            idx: int = int(f(value).hexdigest(), 16) % 32
            if not self.__storage & (1 << idx):
                result = False
                break
        return result
