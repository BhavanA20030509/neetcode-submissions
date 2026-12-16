class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total_sum=0
        left_sum=0
        for num in nums:
            total_sum+=num
        for i ,num in enumerate(nums):
            right_sum=total_sum-left_sum-num
            if left_sum==right_sum:
                return i
            left_sum+=num
        return -1
        