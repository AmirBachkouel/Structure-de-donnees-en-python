from typing import TypeVar, Generic, Optional
T = TypeVar('T')

class SinglyLLNode(Generic[T]):
    def __init__(
            self, 
            data: T, 
            nxt: Optional[SinglyLLNode[T]]=None
        ) -> None:
        self.data = data
        self.nxt = nxt

class Stack(Generic[T]):
    def __init__(self, items: Iterable[] = ()) -> None:
        self._size: int = 0
        self.head: Optional[SinglyLLNode[T]] = None
        for item in items:
            self.push(item)
        
    def is_empty(self) -> bool:
        return self._size == 0 

    def __len__(self) -> int:
        return self._size
        
    def __iter__(self) -> Iterator[T]:
        counter: Optional[SinglyLLNode[T]] = self.head
        while counter is not None:
            yield counter.data
            counter = counter.nxt
    
    def push(self, data: T) -> None:
        node: SinglyLLNode = SinglyLLNode(data, self.head)
        self.head = node
        self._size += 1
    
    def pop(self) -> Optional[T]:
        if self.head is None:
            raise IndexError("pop from empty stack")
            
        data: T = self.head.data
        self.head = self.head.nxt
        self._size -= 1
        
        return data
        
    def peek(self) -> Optional[T]:
        if self.head is None:
            raise IndexError("peek from empty stack")
        
        return self.head.data
        
    def __str__(self) -> None:
        items = " ".join(str(item) for item in reversed(list(self)))
        return f"Stack: [ {items} ]"
        