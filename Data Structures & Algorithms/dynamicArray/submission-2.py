class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.vals = []
        self.size = 0

    def get(self, i: int) -> int:
        return self.vals[i]

    def set(self, i: int, n: int) -> None:
        self.vals[i] = n

    def pushback(self, n: int) -> None:
        self.vals += [n]
        self.size += 1
        if self.size > self.capacity:
            self.resize()  

    def popback(self) -> int:
        t = self.vals[len(self.vals)-1]
        self.vals = self.vals[:-1]
        self.size -= 1
        return t

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return self.size
        
    def getCapacity(self) -> int:
        return self.capacity