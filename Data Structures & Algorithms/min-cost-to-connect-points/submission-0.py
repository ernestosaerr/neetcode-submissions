class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        visited = set()
        total_cost = 0

        heap = [(0,0)]

        while heap:
            weight, node = heapq.heappop(heap)

            if node in visited:
                continue

            visited.add(node)
            total_cost += weight

            for neighbor in range(len(points)):
                if neighbor not in visited:
                    edge_weight = abs(points[node][0] - points[neighbor][0]) + abs(points[node][1] - points[neighbor][1])
                    heapq.heappush(heap, (edge_weight, neighbor))

        return total_cost