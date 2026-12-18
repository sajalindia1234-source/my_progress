class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        
        low = 1
        high = max(nums)

        while low < high:
            mid = (low + high) // 2

            total = sum((x + mid - 1) // mid for x in nums)

            if total <= threshold:
                high = mid
            else:
                low = mid + 1

        return low

        # low = 1
        # high = max(nums)


        # while low <= high:
        #     mid = low+ (high-low)//2
        #     sum =0 
        #     for i in range(len(nums)):
        #         sum +=  (nums[i] + mid - 1) // mid

        #     if sum > threshold:
        #         low = mid+1
        #     else:
        #         ans = mid
        #         high=mid-1  
                 
        # return ans



    







        