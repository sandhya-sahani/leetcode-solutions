class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        num = x
        rn = 0
        
        while num > 0:
            ld = num % 10
            rn = rn * 10 + ld
            num = num // 10
        if rn == x:
            return True
        else:
            return False

        