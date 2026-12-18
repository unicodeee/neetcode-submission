class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visiting = set()



        graph = defaultdict(list)

        # build the pre adj list
        for course, pre in prerequisites:
            graph[course].append(pre)
        
        
        def dfs(course):
            
            
            # cycle 
            if course in visiting:
                return False
            
            # no cousrse needed
            if not graph[course]:
                return True

            visiting.add(course)
         
            # keep on running dfs on preqs
            for preq in graph[course]:
                if not dfs(preq):
                    return False
            
            visiting.remove(course)
            return True

        for course in range(numCourses):
            if not dfs(course): return False
        return True
            
            
        