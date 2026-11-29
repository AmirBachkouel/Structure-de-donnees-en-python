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
    def __init__(self) -> None:
        self._size: int = 0
        self.head: Optional[SinglyLLNode[T]] = None
        
    def is_empty(self) -> bool:
        return self._size == 0 

    def size(self) -> int:
        return self._size
    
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
        
    def printStack(self) -> None:
        counter: SinglyLLNode = self.head
        stack: list[T] = []
        while counter:
            stack.append(counter.data)
            counter = counter.nxt
        
        print("Stack: [ ", end='')
        for i in range(self._size):
            print(f"{stack[self._size -i -1]} ", end='')
        print(']')
        
"""s: Stack[int] = Stack()
for n in (1,2,3):
    s.push(n)
s.printStack()
print(s.pop())
print(s.size())"""