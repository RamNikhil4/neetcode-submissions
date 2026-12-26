class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack =[]
        operations={
            "+":lambda a,b:a+b,
            "-":lambda a,b:a-b,
            "*":lambda a,b:a*b,
            "/":lambda a,b:int(a/b)
        }
        for t in tokens:
            if t in operations:
                a=stack.pop()
                b=stack.pop()
                c=operations[t](b,a)
                stack.append(c)
            else:
                stack.append(int(t))
             
        return stack[0]
        