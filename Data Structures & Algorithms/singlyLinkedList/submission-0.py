class LinkedList:
    
    def __init__(self):
        self.length = 0
        self.vals = []
    
    def get(self, index: int) -> int:
        if index > self.length - 1:
            return -1
        return self.vals[index]

    def insertHead(self, val: int) -> None:
        self.vals = [val] + self.vals
        self.length += 1

    def insertTail(self, val: int) -> None:
        self.vals = self.vals + [val]
        self.length += 1

    def remove(self, index: int) -> bool:
        if index > self.length - 1:
            return False
        self.vals = self.vals[:index] + self.vals[index + 1:]
        self.length -= 1
        return True

    def getValues(self) -> List[int]:
        return self.vals
