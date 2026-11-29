class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        max_len = 0
        while right != len(s):
            longest_str = s[left:right]
            if s[right] in longest_str:
                left += 1
            else:
                right += 1
            max_len = max(max_len, right-left)
        return max_len