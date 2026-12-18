class Trie:
    def __init__(self):

        self.children = {}
        self.word = ""

    def insert(self, word):
        curr = self

        for c in word:
            if c not in curr.children:
                curr.children[c] = Trie()
            curr = curr.children[c]
        
        curr.word = word
        return

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        

        ROWS, COLS = len(board), len(board[0])
    
        root = Trie()

        # build the Trie
        for w in words:
            root.insert(w)
        

        res = []

        visited = set()
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        def dfs(r, c, node):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return False
            if (r, c) in visited or board[r][c] not in node.children:
                return False
            node = node.children[board[r][c]]
            if node.word:
                res.append(node.word)
                node.word = ""
            
            visited.add((r, c))
            for dr, dc in directions:
                dfs(r + dr, c + dc, node)
            
            visited.remove((r, c))

            return False
            

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root)
        return res
                


        