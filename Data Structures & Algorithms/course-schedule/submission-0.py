class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()

        # c = dict()

        c = defaultdict(list)

        for course, pre in prerequisites:
            if pre not in c[course]:
               c[course].append(pre)     


          
        def dfs(i, visited):
            if i in visited:
                return False
            if not c[i]:
                return True

            visited.add(i)
            for each in c[i]: 
                if not dfs(each, visited):
                    return False
            visited.remove(i)
            return True
            
        visited = set()

        for i in range(numCourses):
            if not dfs(i, set()):
                return False
        
        return True
        