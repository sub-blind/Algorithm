import heapq

def solution(operations):
    min_heap, max_heap = [], []
    visited = [False] * len(operations)

    for i, op in enumerate(operations):
        flag, val = op.split()
        val = int(val)

        if flag == "I":
            heapq.heappush(min_heap, (val, i))
            heapq.heappush(max_heap, (-val, i))
            visited[i] = True
        else:
            target = max_heap if val == 1 else min_heap
            while target and not visited[target[0][1]]:
                heapq.heappop(target)
            if target:
                visited[target[0][1]] = False
                heapq.heappop(target)

    while min_heap and not visited[min_heap[0][1]]:
        heapq.heappop(min_heap)
    while max_heap and not visited[max_heap[0][1]]:
        heapq.heappop(max_heap)

    return [-max_heap[0][0], min_heap[0][0]] if min_heap else [0, 0]