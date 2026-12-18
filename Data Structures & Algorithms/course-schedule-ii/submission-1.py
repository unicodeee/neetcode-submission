class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        visited = set()
        visiting = set()
        

        res = []


        graph = defaultdict(list)

        
        

        for course, pre in  prerequisites:
            graph[course].append(pre)

        
        

        def dfs(course):
            preqs = graph[course]

            if course in visiting:
                return False
            if course in visited: # or replace visited set with check if graph[sourse] = []
                return True
            

            
            

            

            visiting.add(course)
            for preq in preqs: # keep going
                if not dfs(preq):
                    return False
            visited.add(course)
            visiting.remove(course)
            
            res.append(course)
            return True

        for i in range(numCourses):
            if not dfs(i): return []
        return res

        
        







            
            