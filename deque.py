from typing import TypeVar, Generic, Optional, Iterable, Iterator
from nodes import DoublyLLNode
T = TypeVar('T')

class Deque(Generic[T]):
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._size: int = 0
        self.front: Optional[DoublyLLNode[T]] = None
        self.back: Optional[DoublyLLNode[T]] = None
        for item in items:
            self.enqueue_back(item)
        
    def is_empty(self) -> bool:
        return self._size == 0 

    def __len__(self) -> int:
        return self._size
        
    def __iter__(self) -> Iterator[T]:
        counter: Optional[DoublyLLNode[T]] = self.front
        while counter is not None:
            yield counter.data
            counter = counter.nxt
    
    def enqueue_front(self, data: T) -> None:
        node: DoublyLLNode[T] = DoublyLLNode(data, nxt=self.front)
        
        if self.front is None:
            self.back = node
        else:
            self.front.prev = node
        self.front = node
        
        self._size += 1
    
    def enqueue_back(self, data: T) -> None:
        node: DoublyLLNode[T] = DoublyLLNode(data, prev=self.back)
        
        if self.front is None:
            self.front = node 
        else:
            self.back.nxt = node
        self.back = node
            
        self._size += 1
    
    def dequeue_front(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("deque from empty deque")
            
        data: T = self.front.data    
        self.front = self.front.nxt
        if self.front is None:
            self.back = None
        else:
            self.front.prev = None
        
        self._size -= 1
        return data
        
    def dequeue_back(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("deque from empty deque")
            
        data: T = self.back.data    
        self.back = self.back.prev
        if self.back is None:
            self.front = None
        else:
            self.back.nxt = None
        
        self._size -= 1
        return data
        
    def peek_front(self) -> Optional[T]:
        if self.front is None:
            raise IndexError("peek from empty deque")
        
        return self.front.data
        
    def peek_back(self) -> Optional[T]:
        if self.back is None:
            raise IndexError("peek from empty deque")
        
        return self.back.data
        
    def __str__(self) -> str:
        items = " ".join(str(item) for item in self)
        return f"Deque: [ {items} ]"   