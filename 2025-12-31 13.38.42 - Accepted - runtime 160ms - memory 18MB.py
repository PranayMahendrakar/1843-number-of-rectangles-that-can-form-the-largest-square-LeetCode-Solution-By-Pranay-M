class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        max_squares = [min(l, w) for l, w in rectangles]
        max_len = max(max_squares)
        return sum(1 for sq in max_squares if sq == max_len)