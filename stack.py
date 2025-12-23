# test the stack in python LIFO 

from collections import deque
class Stack:
    def __init__(self):
        self._Stack = deque()
    
    def push(self, item):
        self._Stack.append(item)

    def pop(self):
        return self._Stack.pop()
    
    def peek(self):
        return self._Stack[-1]
    
    def is_empty(self):
        return not bool (len(self._Stack))
    
    def size(self):
        return len(self._Stack)

