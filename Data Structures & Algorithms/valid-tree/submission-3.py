class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n - 1:
            return False

        graph = {i:[] for i in range (n)}
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        
        def bfs(start):
            queue = deque([start])
            visited.add(start)

            while queue:
                node = queue.popleft()  

                for neighbor in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

            
        bfs(0)

        if len(visited) != n:
            return False
        else:
            return True