class TimeMap:

    def __init__(self):
        self.dict1 = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dict1:
            self.dict1[key] = []

        self.dict1[key].append([timestamp,value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dict1:
            return ""
        ans = ""
        arr = self.dict1[key]
        low = 0
        high = len(arr)-1

        while low<=high:
            mid = (low+high)//2
            if arr[mid][0] > timestamp:
                high = mid-1

            else:
                ans = arr[mid][1]
                low = mid+1

        return ans

# Your TimeMap object will be instantiated and called as such:https://leetcode.com/subscribe/?ref=lp_pl&source=qd$0
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)