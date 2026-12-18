class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        left, right = 0, len(arr)

        while left < right:
            mid = (left + right) // 2

            if arr[mid] - mid - 1 < k:
                left = mid + 1
            else:
                right = mid

        return left + k
        # num = 1
        # for i in arr:
        #     if num == i:
        #         num +=1
        #         continue
        #     elif k>1 and k>i-num:
        #         k -=(i-num)  
        #         num+=i-num+1

        #     else:
        #         while k>1:
        #             k-=1
        #             num+=1
        # if k>1:
        #     while k>1:
        #         k-=1
        #         num+=1
        # return num






        