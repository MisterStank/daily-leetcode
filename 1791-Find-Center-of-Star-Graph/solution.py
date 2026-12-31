class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph = defaultdict(set)
        for x,y in edges:
            graph[x].add(y)
            graph[y].add(x)
        n = len(graph)
        for node,neighbour in graph.items():
            if len(neighbour) == n-1:
                return node