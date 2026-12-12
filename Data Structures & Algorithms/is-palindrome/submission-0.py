class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=0
        r=len(s)-1
        while l<=r:
            if self.isalphanum(s[l]) and self.isalphanum(s[r]):
                if s[l].lower()==s[r].lower():
                    l+=1
                    r-=1
                else:
                    return False
            elif not self.isalphanum(s[l]):
                l+=1
            elif not self.isalphanum(s[r]):
                r-=1
        return True

    def isalphanum(self,c):
        return ((ord('A')<=ord(c)<=ord('Z')) or
               (ord("a")<=ord(c)<=ord("z")) or 
               (ord('0')<=ord(c)<=ord('9')))

        

        