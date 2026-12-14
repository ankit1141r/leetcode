class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        diff_arr=[0]*(len(s)+1)
        for st,e,d in shifts:
            if d==0:
                diff_arr[st]-=1
                diff_arr[e+1]+=1
            else:
                diff_arr[st]+=1
                diff_arr[e+1]-=1
        for i in range(1,len(diff_arr)):
            diff_arr[i]+=diff_arr[i-1]
        s=list(s)
        for i in range(len(s)):
            shift = diff_arr[i] % 26
            new_char = (ord(s[i]) - ord('a') + shift) % 26
            s[i] = chr(new_char + ord('a'))
        return "".join(s)

