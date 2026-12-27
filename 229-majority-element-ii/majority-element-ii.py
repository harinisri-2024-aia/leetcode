class Solution(object):
    def majorityElement(self, nums):
        n=len(nums)
        seen={}
        result=[]
        for num in nums:
            seen[num]=seen.get(num,0)+1
        for num in seen:
            if seen[num]>n//3:
                result.append(num)
        return result
        