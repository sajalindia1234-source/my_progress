class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        low = 1
        high = max(piles)
        ans = -1
        summ = 0
        while low <= high :
            mid = low + (high - low)//2
            summ  = sum((i + mid - 1) // mid for i in piles)
            if h >= summ:
                ans = mid
                high = mid-1
            else:
                low = mid+1
        return ans                 




              
        