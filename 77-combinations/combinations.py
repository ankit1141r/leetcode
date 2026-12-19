class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result=[]
        visit=set()
        arr=[]
        def check(left):
            if len(arr)==k:
                result.append(arr.copy())
                return 
            for num in range(left,n+1):
                if num not in visit:
                    arr.append(num)
                    visit.add(num)
                    check(num+1)
                    arr.pop()
                    visit.remove(num)
        check(1)
        return result