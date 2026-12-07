from typing import TypeVar, Optional, Generic, , Iterable, Iterator
from nodes import SinglyLLNode
T = TypeVar('T')

class Stack(Generic[T]):
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._size: int = 0
        self.front: Optional[SinglyLLNode[T]] = None
        for item in items:
            self.push(item)
        
    def is_empty(self) -> bool:
        return self._size == 0 

    def __len__(self) -> int:
        return self._size
        
    def __iter__(self) -> Iterator[T]:
        counter: Optional[SinglyLLNode[T]] = self.front
        while counter is not None:
            yield counter.data
            counter = counter.nxt
    
    def push(self, data: T) -> None:
        node: SinglyLLNode[T] = SinglyLLNode(data, self.front)
        self.front = node
        self._size += 1
    
    def pop(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("pop from empty stack")
            
        data: T = self.front.data
        self.front = self.front.nxt
        self._size -= 1
        
        return data
        
    def peek(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("peek from empty stack")
        
        return self.front.data
        
    def __str__(self) -> str:
        items = " ".join(str(item) for item in reversed(list(self)))
        return f"Stack: [ {items} ]"