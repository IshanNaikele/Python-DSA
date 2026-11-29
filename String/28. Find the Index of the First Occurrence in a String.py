class Solution:
    def getLPS(self,s):
        first=0
        second=1
        n=len(s)
        lps=[0]*n
        while second<n:
            if s[first]==s[second]:
                lps[second]=first+1
                first+=1
                second+=1
            else :
                if first==0 :
                    second+=1
                else :
                    first=lps[first-1]
        return lps
    def strStr(self, haystack: str, needle: str) -> int:
        lps=self.getLPS(needle)
        first=second=0
        m=len(haystack)
        n=len(needle)

        while first<m and second<n :
            if haystack[first]==needle[second]:
                first+=1
                second+=1
            else :
                if second==0 :
                    first+=1
                else :
                    second=lps[second-1]   
            if second==n:
                return first-second
        return -1
