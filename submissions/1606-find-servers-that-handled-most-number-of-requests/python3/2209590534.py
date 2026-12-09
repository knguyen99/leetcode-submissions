import heapq
class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        request_count = [0] * k

        available = list(range(k))
        busy = []

        for i,a in enumerate(arrival):
            while busy and busy[0][0] <= a:
                _, x = heapq.heappop(busy)
                heapq.heappush(available, i + (x-i) % k)
            
            if available:
                server = heapq.heappop(available) % k
                heapq.heappush(busy, (a + load[i],server))
                request_count[server] += 1
        max_c = max(request_count)
        return [ i for i in range(k) if request_count[i] == max_c ]