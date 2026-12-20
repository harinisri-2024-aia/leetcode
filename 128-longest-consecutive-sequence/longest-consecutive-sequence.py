class Solution(object):
    def longestConsecutive(self, nums):
        s=set(nums)
        longest=0
        for num in s:
            if num-1 not in s:
                count=1
                while num+1 in s:
                    count+=1
                    num+=1
                longest=max(longest,count)
        return longest
        