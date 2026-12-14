class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        diff_arr=[0]*1001
        for p ,s ,e in trips:
            diff_arr[s]+=p
            diff_arr[e]-=p
        current=0
        for num in diff_arr:
            current+=num
            if current>capacity:
                return False
        return True
        
        