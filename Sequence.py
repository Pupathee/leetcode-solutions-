class Solution(object):
    def canMakeSubsequence(self, s, t):
        c=len(s)
        i=j=0
        for arr in t:
            j=max(j+(j<c and arr==s[j]),i+1)
            i+=i<c and arr==s[i]
        return j>=c    
