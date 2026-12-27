class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        ans = 0

        while low<=high:
            mid = (low+high)//2
            days_required = 1
            current_wt = 0
            
            for weight in weights:
                if current_wt + weight > mid:
                    days_required += 1
                    current_wt = weight

                else:
                    current_wt+=weight

            if days_required<=days:
                ans = mid
                high = mid-1

            else:
                low = mid+1

        return ans
    