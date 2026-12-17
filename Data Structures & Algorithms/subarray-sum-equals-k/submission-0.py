class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr_sum=0
        count=0
        freq={0:1}
        for num in nums:
            curr_sum+=num
            prev_sum=curr_sum-k
            if prev_sum in freq:
                count+=freq[prev_sum]
            freq[curr_sum]=freq.get(curr_sum,0)+1
        return count

        