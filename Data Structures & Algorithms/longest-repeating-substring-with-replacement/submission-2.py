class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        left, res = 0, 0
        max_freq = 0

        for right, char in enumerate(s):
            d[char] +=1
            max_freq = max(max_freq,d[char])
            if (right-left+1) - max_freq <=k:
                res = max(res,right-left+1)
            else:
                d[s[left]]-=1
                if not d[s[left]]:
                    del d[s[left]]
                left+=1
        
        return res

