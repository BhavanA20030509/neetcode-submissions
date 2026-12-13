class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        items={}
        for num in nums:
            items[num]=items.get(num,0)+1
        for num,count in items.items():
            if count>len(nums)//2:
                return num
        