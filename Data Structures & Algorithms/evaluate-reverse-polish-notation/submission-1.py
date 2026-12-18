class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens: 
            if token in {"+", '-', "*", "/"}:
                x = stack.pop()
                y = stack.pop()
                match token: 
                    case "+": 
                        stack.append(x + y)
                    case '-':
                        stack.append(y - x)
                    case '*':
                        stack.append(x * y)
                    case '/':
                        stack.append(int(y/x))
            else:
                stack.append(int(token))
        return stack.pop()

            
        