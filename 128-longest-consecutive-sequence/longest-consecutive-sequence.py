class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        ht={}
        for i in nums:
            if i in ht:
                ht[i]+=1
            else:
                ht[i]=1
        c=0
        mx=0
        for j in ht:
            if j-1 not in ht:
                c=1
                while j+c in ht:
                    c+=1
                mx=max(mx,c)
        return mx