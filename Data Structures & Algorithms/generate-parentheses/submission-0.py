class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        def valid(s: str) -> bool:
            open = 0
            for c in s:
                if c == "(":
                    open += 1
                else:
                    open -= 1
                if open < 0:
                    return False
            return open == 0

        res = []

        def dfs(s: str) -> None:
            if len(s) == 2 * n:
                if valid(s):
                    res.append(s)
                return
            
            dfs(s + "(")
            dfs(s + ")")            
            return
        
        dfs("")

        return res