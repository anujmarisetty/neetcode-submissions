class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap=Counter(nums)
        heap=[(-v,k) for k,v in hashmap.items()]
        heapq.heapify(heap)
        answer=[heapq.heappop(heap)[1] for _ in range(k)]
        return answer