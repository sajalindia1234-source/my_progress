class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        num = 1
        for i in arr:
            if num == i:
                num +=1
                continue
            elif k>1 and k>i-num:
                k -=(i-num)  
                num+=i-num+1

            else:
                while k>1:
                    k-=1
                    num+=1
        if k>1:
            while k>1:
                k-=1
                num+=1
        return num






        