class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            n = -n
            negative = True
        else:
            negative = False

        result = 1.0

        while n > 0:
            if n % 2 == 1:
                result = result * x

            x = x * x
            n = n // 2

        if negative:
            result = 1 / result

        return result
        