class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x < 0:
            return False   # negative numbers are not palindrome
        
        temp = x
        rev = 0
        while x > 0:
            r = x % 10
            rev = rev * 10 + r
            x = x // 10
        
        return temp == rev
