class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        m = max(candies)
        return [x + extraCandies >= m for x in candies]