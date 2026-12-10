class Solution(object):
    def isPalindrome(self, s):

        clean_s = ""
        for ch in s:
            if ch.isalnum():
                clean_s += ch.lower()
        
        
        reversed_s = ""
        for ch in clean_s:
            reversed_s = ch + reversed_s
            
        
        return clean_s == reversed_s