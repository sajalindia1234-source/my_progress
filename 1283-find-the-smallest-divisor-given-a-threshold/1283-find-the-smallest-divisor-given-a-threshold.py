class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low = 1
        high = max(nums)
        sum=0

        while low <= high:
            mid = low+ (high-low)//2
            for i in range(len(nums)):
                sum +=  (nums[i] + mid - 1) // mid

            if sum > threshold:
                low = mid+1
            else:
                ans = mid
                high=mid-1  
            sum =0      
        return ans



    







        