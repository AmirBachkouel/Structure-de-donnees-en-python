from typing import TypeVar, Generic, Optional, Iterable, Iterator
from nodes import SinglyLLNode
T = TypeVar('T')

class SinglyLLNode(Generic[T]):
    def __init__(
            self, 
            data: T, 
            nxt: Optional[SinglyLLNode[T]]=None
        ) -> None:
        self.data = data
        self.nxt = nxt

class Queue(Generic[T]):
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._size: int = 0
        self.front: Optional[SinglyLLNode[T]] = None
        self.back: Optional[SinglyLLNode[T]] = None
        for item in items:
            self.enqueue(item)
        
    def is_empty(self) -> bool:
        return self._size == 0 

    def __len__(self) -> int:
        return self._size
        
    def __iter__(self) -> Iterator[T]:
        counter: Optional[SinglyLLNode[T]] = self.front
        while counter is not None:
            yield counter.data
            counter = counter.nxt
    
    def enqueue(self, data: T) -> None:
        node: SinglyLLNode[T] = SinglyLLNode(data)
        
        if self.front is None:
            self.front = node 
        else:
            self.back.nxt = node
        self.back = node
            
        self._size += 1
    
    def dequeue(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("deque from empty queue")
            
        data: T = self.front.data    
        self.front = self.front.nxt
        if self.front is None:
            self.back = None
        
        self._size -= 1
        return data
        
    def peek(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("peek from empty queue")
        
        return self.front.data
        
    def __str__(self) -> str:
        items = " ".join(str(item) for item in self)
        return f"Queue: [ {items} ]"    