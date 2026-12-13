class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        seen = dict()

        for i, num in enumerate(nums):
            if num in seen:
                return True
            seen[num] = i
            if len(seen) > k:
               seen.pop(next(iter(seen)))

        return False