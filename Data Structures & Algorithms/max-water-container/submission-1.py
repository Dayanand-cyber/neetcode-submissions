class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        best_area=0
        while r>l:
            left_height=heights[l]
            right_height=heights[r]
            breath=r-l
            short_height=min(left_height,right_height)
            best_area=max(best_area,short_height*breath)
            if left_height>=right_height:
                while r>l and right_height>=heights[r]:
                    r-=1
            else:
                while r>l and left_height>=heights[l]:
                    l+=1
        return best_area
