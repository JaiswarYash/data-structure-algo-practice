class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        i = 1
        for j in range(1, len(nums)):
            if nums[j] != nums[i-1]:
                nums[i] = nums[j]
                i += 1
        return i

# 1. If the array is non-empty, initialize i to 1.
#    The first element is always unique.
# 2. Use j to scan the array starting at index 1.
# 3. Compare nums[j] with the last unique value, nums[i - 1].
# 4. If they differ, write nums[j] to nums[i] and increment i.
# 5. Increment j to continue scanning. When the scan is complete, return i.
# 6. Time complexity: O(n), since each element is checked once.
# 7. Space complexity: O(1), since the array is modified in place.