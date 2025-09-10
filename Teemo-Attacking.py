class Solution:
    def findPoisonedDuration(self, timeSeries: List[int], duration: int) -> int:
        result = duration
        for a, b in pairwise(timeSeries):
            result += min(duration, b - a)
        return result
            
            


