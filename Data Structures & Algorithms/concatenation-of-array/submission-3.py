class Solution:
    def getConcatenation(self, nums):
        result=[]
        for i in range(2):
            for num in nums:
                result.append(num)
            
        return result