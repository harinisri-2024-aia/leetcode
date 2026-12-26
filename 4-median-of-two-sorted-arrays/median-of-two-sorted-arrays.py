class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1
        m=len(nums1)
        n=len(nums2)
        low=0
        high=m
        while low<=high:
            partition1=(low+high)//2
            partition2=(m+n+1)//2-partition1
            maxleft1=float('-inf') if partition1==0 else nums1[partition1-1]
            minright1=float('inf') if partition1==m else nums1[partition1]
            maxleft2=float('-inf') if partition2==0 else nums2[partition2-1]
            minright2=float('inf') if partition2==n else nums2[partition2]
            if maxleft1<=minright2 and maxleft2<=minright1:
                if (m+n)%2==1:
                    return max(maxleft1,maxleft2)
                return (max(maxleft1,maxleft2)+min(minright1,minright2)) / 2.0
            elif maxleft1>minright2:
                high=partition1-1
            else:
                low=partition1+1        