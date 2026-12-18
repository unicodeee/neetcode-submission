class TrieNode:
    def __init__(self):
        self.children = {}
        self.isLast = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()


    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.isLast = True
        return

    def search(self, word: str) -> bool:

        curr = self.root
        

        def dfs(i, node):

            if i == len(word):
                if node.isLast:
                    return True
                return False
            
            
            # no more children: return False
            if not node.children: return False

            

            if word[i] == '.':
                for c in node.children:
                    if dfs(i + 1, node.children[c]): return True
                return False
            else:
                if word[i] not in node.children: return False
                return dfs(i + 1, node.children[word[i]])
            
            
        return dfs(0, curr)
        
        

        
                
        
