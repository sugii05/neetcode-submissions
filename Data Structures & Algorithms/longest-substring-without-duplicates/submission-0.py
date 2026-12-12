class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) == 1:
            return len(s)
        hash_map = {}
        left = 0
        right = 0 

        best = 0
        curr = 0

        while right < len(s):
            if s[right] not in hash_map:
                hash_map[s[right]] = right
                curr += 1
            else:
                left = hash_map[s[right]] + 1
                curr = right - left + 1 
                hash_map[s[right]] = right 
            right += 1
            best = max(best, curr)

        return best

        