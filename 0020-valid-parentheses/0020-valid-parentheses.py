class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        n = len(s)

        for i in range(n):
            if s[i] in ['(', '[', '{']:
                stack.append(s[i])

            else:
                if not stack:
                    return False
                    
                if s[i] == ')':
                    if stack[-1] == '(':
                        stack.pop()
                    else:
                        return False

                elif s[i] == ']':
                    if stack[-1] == '[':
                        stack.pop()
                    else:
                        return False

                elif s[i] == '}':
                    if stack[-1] == '{':
                        stack.pop()
                    else:
                        return False

        return len(stack) == 0


        