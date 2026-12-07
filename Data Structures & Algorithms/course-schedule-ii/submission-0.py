class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list = [[] for _ in range(numCourses)]
        indegree = defaultdict(int) # course(int) to current indegree
        q = deque()
        result = []
        for to, fromm in prerequisites:
            adj_list[fromm].append(to)
            indegree[to] += 1
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        while q:
            course = q.popleft()
            result.append(course)
            for nei in adj_list[course]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        return result if len(result) == numCourses else []
        
        