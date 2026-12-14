class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        left = 0
        max_average = float('-inf')
        cur_sum = 0

        for right in range(len(nums)):
            cur_sum += nums[right]
            if (right - left+1) > k:
                cur_sum -= nums[left]
                left += 1
            if (right - left+1) == k:
                max_average = max(max_average, cur_sum/k)
            
        return max_average
