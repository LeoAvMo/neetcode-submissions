class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+","-","*","/"}

        for token in tokens:
            if token not in operators:
                stack.append(token)
            else:
                top = stack[-1]
                pre_top = stack[-2]
                result = int((eval(f"{pre_top} {token} {top}")))
                stack.pop()
                stack.pop()
                stack.append(result)

        return int(stack[-1])
