class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token in ["+", "-", "*", "/"]:
                match token:
                    case "+":
                        stack.append(int(stack.pop()) + int(stack.pop()))
                        print(stack)
                    case "-":
                        stack.append(-(int(stack.pop()) - int(stack.pop())))
                        print(stack)
                    case "*":
                        stack.append(int(stack.pop()) * int(stack.pop()))
                        print(stack)
                    case "/":
                        i = stack.pop()
                        j = stack.pop()
                        stack.append(int(j) / int(i))
                        print(stack)
            else:
                stack.append(int(token))
        return int(stack.pop())