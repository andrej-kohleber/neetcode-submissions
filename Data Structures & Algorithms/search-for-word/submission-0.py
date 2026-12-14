class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, i: int) -> bool:
            if not (0 <= r < rows and 0 <= c < cols): 
                return False
            if board[r][c] == "#":
                return False
            if board[r][c] != word[i]:
                return False

            if i == len(word) - 1:
                return True
            
            ch = board[r][c]
            board[r][c] = "#"

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if dfs(nr, nc, i + 1):
                    board[r][c] = ch
                    return True

            board[r][c] = ch            

            return False
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
