class Solution:
    def fib(self, n: int) -> int:
        def febonaki(n):
            if n==0 or n==1:
                return n
            return febonaki(n-1)+febonaki(n-2)
        return febonaki(n)


        