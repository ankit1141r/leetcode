class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result=[]
        def check(left,target,arr):
            if target==0:
                result.append(arr)
                return 
            if target<0:
                return 
            for num in range(left,len(candidates)):
                check(num,target-candidates[num],arr+[candidates[num]])
        check(0,target,[])
        return result