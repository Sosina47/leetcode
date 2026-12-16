class Solution:
    def isPalindrome(self, x: int) -> bool:
        stringX = str(x)
        reversedStr = stringX[::-1]
        if stringX == reversedStr:
            return True
        else:
            return False