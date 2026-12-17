class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        last = None
        first = None
        
        low = 0
        high =  len(nums)-1
        ans = []
        while low <= high:
            mid = (low + high) // 2

            if nums[mid] > target:
                high = mid - 1
            elif nums[mid] < target :
                low = mid + 1
            else:
                first = mid
                high = mid -1
                
         

        low = 0
        high =  len(nums)-1
        ans = []
        while low <= high:
            mid = low + (high-low) // 2

            if nums[mid] > target:
                high = mid - 1
            elif nums[mid] < target :
                low = mid + 1
            else:
                last= mid
                low = mid + 1
        if first== None :
            first,last =-1,-1         

 


        ans.append(first)
        ans.append(last)
        return ans

        