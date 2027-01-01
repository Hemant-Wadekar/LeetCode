class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        t = []
        for i in s:
            if i.isalnum():
                t.append(i.lower())
        return t == t[::-1]
       