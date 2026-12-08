
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n=len(nums)
        total=sum(nums)
        prefix=0
        mini=float('inf')
        ans=0

        for i in range(n):
            prefix+=nums[i]

            left=prefix//(i+1)

            if i==n-1:
                right=0
            else:
                right=(total-prefix)//(n-i-1)

            diff=abs(left-right)

            if diff<mini:
                mini=diff
                ans=i

        return ans
