class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arry_s = list(s)
        arry_t = list(t)

        arry_s.sort()
        arry_t.sort()

        return arry_s == arry_t