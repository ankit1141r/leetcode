class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        n = len(fruits) 
        mx_len = 0  
        j = 0
        mp = {}
        for i in range(n):
            mp[fruits[i]] = mp.get(fruits[i],0) + 1
            while len(mp) > 2:
                mp[fruits[j]] -= 1
                if mp[fruits[j]] == 0:
                    del mp[fruits[j]]
                j += 1
            mx_len = max(mx_len,i - j + 1)
        return mx_len
        