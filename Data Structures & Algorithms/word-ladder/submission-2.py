class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        edges = defaultdict(set)


        def pattern(s: str):
            for i in range(len(s)):
                pattern = s[:i] + "_" + s[i+1:]
                edges[pattern].add(s)
                
        pattern(beginWord)
        for word in wordList:
            pattern(word)

        print(edges)

        q = deque()
        q.append(beginWord)
        
        visit = set()
        res = 0
        while q:
            res += 1
            for i in range(len(q)):
            
                word = q.popleft()
                if word == endWord:
                    return res
                
                visit.add(word)

                for i in range(len(word)):
                    pattern = word[:i] + "_" + word[i+1:]
                    if edges[pattern]:
                        for nextW in edges[pattern]:
                            if nextW not in visit:
                                q.append(nextW)
                                
        

        return 0
                        
                
        

        


            

        