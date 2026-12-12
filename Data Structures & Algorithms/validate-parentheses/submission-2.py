class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        closed = {')':'(', '}':'{', ']':'['}
        for c in s:
            if c not in closed:
                stk.append(c)
            else:
                if stk and closed[c] == stk[-1]:
                    stk.pop()
                else:
                    return False
        
        return not stk