class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n=len(s)
        m=len(t)
        if n>m:
            return False
        pre=[m]*n
        j=0
        for i in range(n):
            while j<m and t[j]!=s[i]:
                j+=1
            if j<m:
                pre[i]=j
                j+=1
            else:
                break
        if pre[-1]<m:
            return True
        suff=[-1]*n
        j=m-1
        for i in range(n-1,-1,-1):
            while j>=0 and t[j]!=s[i]:
                j-=1
            if j>=0:
                suff[i]=j
                j-=1
            else:
                break
        for i in range(n):
            l=pre[i-1] if i>0 else -1
            r=suff[i+1] if i+1<n else m
            if l+1<r:
                return True
        return False
