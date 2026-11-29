class Solution:
	def getLPSLength(self, s):
		first=0
		second=1
		n=len(s)
		if n==0 :
		    return 0
		lps=[0]*n
		
		while second < n:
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