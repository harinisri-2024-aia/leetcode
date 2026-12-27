class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        n=len(grid)
        seen={}
        missing=0
        repeated=0
        for row in grid:
            for num in row:
                seen[num]=seen.get(num,0)+1
                if seen[num]==2:
                   repeated=num
        for num in range(1,n*n+1):
            if num not in seen:
                missing=num
        return [repeated,missing]