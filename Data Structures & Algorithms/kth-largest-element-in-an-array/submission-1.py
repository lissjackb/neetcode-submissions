class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []
        
        for el in nums:
            heapq.heappush(h,el)
            while len(h) > k:
                heapq.heappop(h)
             
        
        
        return h[0]