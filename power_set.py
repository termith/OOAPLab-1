from hash_table import HashTable


class PowerSet[T](HashTable[T]):

    def __init__(self, capacity: int) -> None:
        """
        Предусловие: capacity > 0
        Постусловие: создан экземпляр множества ёмкостью capacity
        """
        super().__init__(capacity)

    def union(self, rhs: PowerSet[T]) -> PowerSet[T]:
        result = PowerSet[T](self.capacity() + rhs.capacity())
        for element in self:
            result.add(element)
        for element in rhs:
            result.add(element)
        return result

    def intersection(self, rhs: PowerSet[T]) -> PowerSet[T]:
        result = PowerSet[T](self.capacity())
        for element in self:
            if rhs.contains(element):
                result.add(element)
        return result

    def difference(self, rhs: PowerSet[T]) -> PowerSet[T]:
        result = PowerSet[T](self.capacity())
        for element in self:
            if not rhs.contains(element):
                result.add(element)
        return result

    def is_subset(self, rhs: PowerSet[T]) -> bool:
        result = True
        for element in rhs:
            if not self.contains(element):
                result = False
                break
        return result

    def equals(self, rhs: PowerSet[T]) -> bool:
        result = True
        for element in self:
            if not rhs.contains(element):
                result = False
                break
        else:
            for element in rhs:
                if not self.contains(element):
                    result = False
                    break
        return result
