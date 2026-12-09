class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low=1
        high=max(piles)
        ans=high
        while low<=high:
            mid=(low+high)//2
            hk=0
            for x in piles:
                hk+=math.ceil(x/mid)

            if hk>h:
                low=mid+1
            else:
                
                ans=mid
                high=mid-1
        return ans



        