class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        if n == 0:
            return 1
        if n == 1:
            return x
        if n == -1:
            return 1/x
        if n < 0: 
            x = 1 / x
            n = -n
        while n > 0:
            
            if n % 2 == 1:
                res *=x
            
            n //= 2 
            x*=x

        return res   