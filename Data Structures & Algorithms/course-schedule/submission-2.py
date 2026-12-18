class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        

        inDegree = [0] * numCourses

        adj = [[] for i in range(numCourses)]

        for course, preq in prerequisites:
            
            inDegree[preq] += 1
            adj[course].append(preq)

        q = deque()

        for i in range(len(inDegree)):
            if inDegree[i] == 0:
                q.append(i)
        
        

        finish = 0
        while q:
            node = q.popleft()
            finish += 1
            

            for nei in adj[node]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)
            
        
        return finish == numCourses
            
                 
