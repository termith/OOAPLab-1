class Node[T]:
    prev: Node[T] | None
    next: Node[T] | None
    value: T 

class LinkedList[T]:

    """
-- head -- установить курсор на первый узел в списке;
-- tail -- установить курсор на последний узел в списке;
-- right -- сдвинуть курсор на один узел вправо;
-- get -- получить значение текущего узла;
-- put_right(значение) -- вставить следом за текущим узлом 
                      новый узел с заданным значением;
-- put_left(значение) -- вставить перед текущим узлом 
                      новый узел с заданным значением;
-- remove -- удалить текущий узел 
             (курсор смещается к правому соседу, если он есть, 
              в противном случае курсор смещается к левому соседу, 
              если он есть);
-- clear -- очистить список;
-- size -- посчитать количество узлов в списке;
-- add_to_empty(значение) -- добавить новый узел в пустой список.

Кроме того, из соображений эффективности и удобства пользователей желательно добавить такие операции (хотя они и сводимы к другим элементарным операциям):

-- add_tail(значение) -- добавить новый узел в хвост списка;
-- replace(значение) -- заменить значение текущего узла на заданное;
-- find(значение) -- установить курсор на следующий узел 
                  с искомым значением (по отношению к текущему узлу);
-- remove_all(значение) -- удалить в списке все узлы с заданным значением;
-- is_head -- находится ли курсор в начале списка?
-- is_tail -- находится ли курсор в конце списка?
-- is_value -- установлен ли курсор на какой-либо узел в списке 
              (по сути, непустой ли список).

    """

    __head: Node[T] | None = None
    __tail: Node[T] | None = None
    __current: Node[T] | None = None

    def head(self) -> None:
        raise NotImplementedError
    
    def tail(self) -> None:
        raise NotImplementedError
    
    def right(self) -> None:
        raise NotImplementedError

    def get(self) -> T | None:
        raise NotImplementedError

    def put_right(self, value: T) -> None:
        raise NotImplementedError
    
    def put_left(self, value: T) -> None:
        raise NotImplementedError

    def remove(self) -> None:
        raise NotImplementedError
    
    def clear(self) -> None:
        raise NotImplementedError

    def add_to_empty(self, value: T) -> None:
        raise NotImplementedError

    def add_tail(self, value: T) -> None:
        raise NotImplementedError

    def replace(self, value: T) -> None:
        raise NotImplementedError

    def find(self, value: T) -> None:
        raise NotImplementedError

    def remove_all(self, value: T) -> None:
        raise NotImplementedError

    def is_head(self) -> bool:
        raise NotImplementedError

    def is_tail(self) -> bool:
        raise NotImplementedError

    def is_value(self) -> bool:
        raise NotImplementedError

    