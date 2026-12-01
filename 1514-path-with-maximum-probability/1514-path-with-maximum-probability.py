import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start_node, end_node):

        graph = [[] for i in range(n)]

        for i in range(len(edges)):
            u, v = edges[i]
            p = succProb[i]

            graph[u].append((v, p))
            graph[v].append((u, p))

        prob = [0.0] * n
        prob[start_node] = 1.0

        pq = [(-1.0, start_node)]

        while pq:
            p, node = heapq.heappop(pq)
            p = -p

            if node == end_node:
                return p

            if p < prob[node]:
                continue

            for neighbor, edge_prob in graph[node]:
                new_prob = p * edge_prob

                if new_prob > prob[neighbor]:
                    prob[neighbor] = new_prob
                    heapq.heappush(pq, (-new_prob, neighbor))

        return 0.0