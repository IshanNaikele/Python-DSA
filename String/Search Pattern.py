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
        ans=list()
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
                ans.append(first-second)
                second=lps[second-1]
        return ans
    def search(self, pat, txt):
        if len(pat)==0:
            return {}
        ans=self.strStr(txt,pat)
        return ans
        