class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #[0, 1, 2, 3, ..]
        # 2          1.  1

        charCountS = [0] * 26
        charCountT = [0] * 26
        for c in s:
            charCountS[ord(c) - ord('a')] += 1
        
        for c in t:
            charCountT[ord(c) - ord('a')] += 1
        return charCountS == charCountT

