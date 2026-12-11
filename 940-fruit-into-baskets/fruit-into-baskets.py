class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        def check(mid):
            freq={}
            left=0
            for right in range(len(fruits)):
                freq[fruits[right]]=freq.get(fruits[right],0)+1
                if right-left+1>mid:
                    freq[fruits[left]]-=1
                    if freq[fruits[left]]==0:
                        del freq[fruits[left]]
                    left+=1
                if right-left+1==mid and len(freq)<=2:
                    return True
            return False



        if len(fruits)<=2:
            return len(fruits)
        low=1
        high=len(fruits)
        ans=0
        while low<=high:
            mid=low+(high-low)//2
            if check(mid):
                ans=mid
                low=mid+1
            else:
                high=mid-1
        return ans

        