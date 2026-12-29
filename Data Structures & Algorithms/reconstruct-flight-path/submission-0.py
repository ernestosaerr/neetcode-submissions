class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        result  = []
        graph = defaultdict(list)

        for src, dst in tickets:
            graph[src].append(dst)

        for src in graph:
            graph[src].sort(reverse=True)

        def dfs(node):
            while graph[node]:
                neighbor = graph[node].pop()
                dfs(neighbor)

            result.append(node)

        dfs('JFK')

        return result [::-1]  
