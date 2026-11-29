class Solution:
    def getLPS(self,s):
        first=0
        second=1
        n=len(s)
        lps=[0]*n
        while second<n :
            if s[first]==s[second]:
                lps[second]=first+1
                first+=1
                second+=1
            else :
                if first==0:
                    second+=1
                else :
                    first=lps[first-1]
        return lps

    def KMP(self,a,b,lps):
        first=second=0
        m=len(a)
        n=len(b)

        while first<m and second<n:
            if a[first]==b[second]:
                first+=1
                second+=1
            else :
                if second==0 :
                    first+=1
                else :
                    second=lps[second-1]
            if second==n:
                return True
        return False
                    
    def repeatedStringMatch(self, a: str, b: str) -> int:
        repeat=0
        temp=""
        lps=self.getLPS(b)
        while len(temp)<len(b):
            temp+=a
            repeat+=1
        if(self.KMP(temp,b,lps)) :
            return repeat
        temp+=a
        repeat+=1
        if(self.KMP(temp,b,lps)) :
            return repeat
        return -1
