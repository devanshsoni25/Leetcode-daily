
class Solution:
    def binary_search(self, mid):
        if self.nums[mid] == self.target:
            return True

        elif self.nums[mid] > self.target:
            self.high = mid - 1

        else:
            self.low = mid + 1

        return False

    def search(self, nums: list[int], target: int) -> int:
        self.low = 0
        self.high = len(nums) - 1
        self.nums = nums
        self.target = target

        while self.low <= self.high:
            mid = (self.low + self.high) // 2

            if self.binary_search(mid):
                return mid

        return -1
