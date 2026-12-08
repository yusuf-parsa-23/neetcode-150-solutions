class Solution:
    def isPalindrome(self, s: str) -> bool:
        left,right = 0, len(s)-1

        a = s.lower()

        while left < right:

            if not a[left].isalnum():
                left += 1
            
            elif not a[right].isalnum():
                right -= 1
            
            elif a[left] != a[right]:
                return False
            
            else:
                left += 1
                right -= 1
        
        return True
