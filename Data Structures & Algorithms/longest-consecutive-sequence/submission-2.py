class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set(nums)
        max_len=0
        for num in seen:
            if num-1 not in seen:
                current=num
                count=1
                while current+1 in seen:
                    current+=1
                    count+=1
                max_len=max(max_len,count)
        return max_len
        