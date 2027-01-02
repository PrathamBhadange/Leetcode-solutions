class Solution:
    def secondHighest(self, s: str) -> int:
        heap = []

        for ch in set(s):
            if ch.isdigit():
                heapq.heappush(heap, int(ch))

            if len(heap) > 2:
                heapq.heappop(heap)

        if len(heap) < 2:
            return -1

        return heap[0]