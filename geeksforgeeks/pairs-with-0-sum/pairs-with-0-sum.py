class Solution:
    def getPairs(self, arr: list[int]) -> list[list[int]]:
        # code here
        p=[]
        l=0
        arr.sort()
        r=len(arr)-1
        while l<r :
            if arr[l]+arr[r]==0:
                p.append([arr[l],arr[r]])
                l+=1
                r-=1
                while l<r and arr[l]==arr[l-1]:
                    l+=1
                while l<r and arr[r]==arr[r+1]:
                    r-=1
            elif arr[l]+arr[r]<0:
                l+=1
            else:
                r-=1
        return p