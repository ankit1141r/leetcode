class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result=[]
        arr=[]
        def check(left):
            if len(arr)==k:
                result.append(arr.copy())
                return 
            for num in range(left,n+1):
                arr.append(num)
                check(num+1)
                arr.pop()
        check(1)
        return result