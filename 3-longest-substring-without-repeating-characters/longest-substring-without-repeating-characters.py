class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_map = {}
        n = len(s)
        left = 0
        max_len = 0

        for right in range(n):
            ch = s[right]
            if ch in char_map and char_map[ch] >= left:
                left = char_map[ch] + 1

            char_map[ch] = right
            length = right - left + 1
            max_len = max(max_len, length)

        return max_len