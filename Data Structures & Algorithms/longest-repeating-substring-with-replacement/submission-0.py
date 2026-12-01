class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        left, res = 0, 0

        for right, char in enumerate(s):
            d[char] +=1
            if (right-left+1) - max(d.values()) <=k:
                res = max(res,right-left+1)
            else:
                d[s[left]]-=1
                left+=1
        
        return res

