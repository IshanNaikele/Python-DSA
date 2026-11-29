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
        return lps[n-1]
            
    def minChar(self, s):
        rev=s[::-1]
        ans=s+'3'+rev
        n=len(s)
        return n-self.getLPS(ans)