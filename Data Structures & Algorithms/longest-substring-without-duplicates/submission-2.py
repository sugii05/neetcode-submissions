class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) == 1:
            return len(s)
        hash_map = {}
        left = 0
        right = 0 

        best = 1
#abba
        while right < len(s):
            if s[right] not in hash_map or hash_map[s[right]] < left:
                hash_map[s[right]] = right
                
            else:
                left = hash_map[s[right]] + 1
                hash_map[s[right]] = right 
            
            right += 1
            best = max(best, right - left)

        return best

        