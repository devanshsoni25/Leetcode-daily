class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        n = len(arr)
        low = 0
        high = n-1
        n_comp = n-k

        while low < high and n_comp != 0:
            arrlow = arr[low]
            arrhigh = arr[high]

            if abs(arrlow-x)>abs(arrhigh-x):
                low+=1
                n_comp-=1

            else:
                high-=1
                n_comp-=1

        return arr[low:high+1]

           
