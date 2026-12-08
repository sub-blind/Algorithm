import heapq

def solution(scoville, K):
    heap = scoville[:]
    heapq.heapify(heap)
    count = 0

    while len(heap) >= 2 and heap[0] < K:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        new_score = a + (b * 2)
        heapq.heappush(heap, new_score)
        count += 1

    if heap[0] < K:
        return -1

    return count