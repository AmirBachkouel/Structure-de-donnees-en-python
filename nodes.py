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
        
class DoublyLLNode(Generic[T]):
    def __init__(
            self, 
            data: T, 
            prev: Optional[SinglyLLNode[T]]=None,
            nxt: Optional[SinglyLLNode[T]]=None
        ) -> None:
        self.data = data
        self.nxt = nxt
        self.prev = prev