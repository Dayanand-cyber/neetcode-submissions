class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l=1
        r=max(piles)
        res=r
        while r>=l:
            m=l+(r-l)//2
            hours=0
            for i in piles:
                hours+=math.ceil(i/m)
            if h>=hours:
                res=min(res,m)
                r=m-1
            else:
                l=m+1
        return res