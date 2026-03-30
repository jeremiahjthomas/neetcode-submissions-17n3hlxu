class Solution:
    def isValid(self, s: str) -> bool:
        # - iterate through these elements
        # - if the element is an open bracket push to stack
        # - if the elemtn is closed bracket 
        #     - check if the open counterpart is at top of stack
        #     - if not return false
        #     - if so pop and then continue
        # - if size of stack is not zero return false
        # - if size of stack is zero return true
        opens = {
            '(', '{', '['
        }
        closed = {
            ')':'(', 
            '}':'{', 
            ']':'['
        }
        stack = []
        for b in s:
            if b in opens:
                stack.append(b)
            else:
                if len(stack) == 0:
                    return False
                if closed[b] == stack[-1]:
                    stack = stack[:-1]
                else:
                    return False
        if len(stack) != 0:
            return False
        return True