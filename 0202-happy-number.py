class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        
        seen = set()
        while n != 1:
            total = 0
            while n > 0:
                total = total + ((n % 10) ** 2)
                n = n // 10
            
            if total in seen:
                return False
            else:
                seen.add(total)
            
            n = total
            
        return True