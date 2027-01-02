class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f={}
        for i in range(len(nums)):
            f[nums[i]]= f.get(nums[i],0)+1
        sorted_elements = sorted(f.keys(), key=lambda x: f[x], reverse=True)
        return sorted_elements[:k]