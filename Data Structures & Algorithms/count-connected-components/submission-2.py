class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = defaultdict(list)

        for v1, v2 in edges:
            adjList[v1].append(v2)
            adjList[v2].append(v1)

        visited = set()
        components = 0

        def dfs(v):
            if v in visited:
                return

            visited.add(v)
            for edge in adjList[v]:
                dfs(edge)

        for v in adjList:
            if v in visited:
                continue
            else:
                components += 1
                dfs(v)

        return components + (n - len(adjList))
