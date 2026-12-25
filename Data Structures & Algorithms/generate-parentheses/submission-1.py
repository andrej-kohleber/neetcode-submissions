class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        cur = []

        def dfs(open_count, close_count) -> None:
            if len(cur) == 2 * n:
                res.append("".join(cur))
                return
            
            if open_count < n:
                cur.append("(")
                dfs(open_count + 1, close_count)
                cur.pop()

            if close_count < open_count:
                cur.append(")")
                dfs(open_count, close_count + 1)
                cur.pop()        
        
        dfs(0, 0)

        return res