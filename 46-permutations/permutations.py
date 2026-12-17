class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[]
        visit=set()
        arr=[]
        def check():
            if len(arr)==len(nums):
                result.append(arr.copy())
                return 
            for num in nums:
                if num not in visit:
                    arr.append(num)
                    visit.add(num)
                    check()
                    arr.pop()
                    visit.remove(num)
        check()
        return result

        