
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None      # сюда кладём слово в терминальном узле


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # ------------------------------------------------------------------
        # Шаг 1. Trie из слов. Это твой addWord из LC 211, буква в букву.
        #         Но: при находке нужно знать само слово, а не только факт
        #         "здесь кончается слово". Что положить в узел, чтобы
        #         не собирать строку из символов пути?
        # ------------------------------------------------------------------
        root = TrieNode()
        
        for word in words:
            # TODO 1
            cur = root
            for c in word:
                if c not in cur.children:
                    cur.children[c] = TrieNode()
                cur = cur.children[c]
            cur.word = word                            

        rows, cols = len(board), len(board[0])
        found = set()          # set, потому что одно слово находится многими путями

        def dfs(r: int, c: int, node: TrieNode) -> None:
            ch = board[r][c]
            if ch not in node.children:
                return            
            child = node.children[ch]
            if child.word is not None:
                found.add(child.word)

            board[r][c] = "#"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, child)
            board[r][c] = ch

            # ------------------------------------------------------------------
            # Шаг 2. Один шаг DFS.
            #   2.1 буква = board[r][c]; если её нет в node.children — return.
            #   2.2 спуститься в ребёнка и проверить, не конец ли это слова.
            #       если конец — found.add(...)
            #   2.3 пометить клетку занятой, обойти 4 соседа в пределах сетки,
            #       снять пометку.
            # Подсказка: пометку удобно делать прямо в board (например, "#"),
            # но тогда не забудь вернуть букву назад при выходе.
            # ------------------------------------------------------------------

        # ------------------------------------------------------------------
        # Шаг 3. Запустить dfs из каждой клетки с root в качестве узла.
        # ------------------------------------------------------------------
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return list(found)