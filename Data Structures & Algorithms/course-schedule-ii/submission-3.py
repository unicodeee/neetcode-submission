from collections import defaultdict
from typing import List

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)

        # Make sure all courses are keys in the graph
        for i in range(numCourses):
            graph[i] = []

        for course, pre in prerequisites:
            graph[course].append(pre)

        visiting = set()
        res = []

        def dfs(course):
            if course in visiting:
                return False
            if graph[course] == []:
                if course not in res:
                    res.append(course)
                return True

            visiting.add(course)
            for pre in list(graph[course]):
                if not dfs(pre):
                    return False

            visiting.remove(course)
            graph[course] = []  # mark as visited
            res.append(course)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return res
