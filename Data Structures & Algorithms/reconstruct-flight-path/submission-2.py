class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        nodes = defaultdict(list)
        for orig, dest in tickets:
            heapq.heappush(nodes[orig], dest)

        def dfs(orig: str):
            path = [orig]
            last = []
            while nodes[orig]:
                dest = heapq.heappop(nodes[orig])
                subpath = dfs(dest)
                if subpath[-1] == orig:
                    path += subpath
                else: 
                    last = subpath
            return path + last

        return dfs("JFK")