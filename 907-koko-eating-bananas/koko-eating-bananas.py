class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)

        while low<=high:
            mid = (low+high)//2
            total_hour = 0

            for i in range(len(piles)):
                hours = piles[i]//mid

                if piles[i]%mid != 0:
                    hours+=1

                total_hour += hours

            if total_hour>h:
                low = mid+1

            else:
                ans = mid
                high = mid-1

        return ans