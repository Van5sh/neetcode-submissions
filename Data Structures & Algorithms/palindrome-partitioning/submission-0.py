class Solution:
    def isPali(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res = []
        part = []

        def parti(idx):
            if idx >= len(s):
                res.append(part.copy())
                return

            for i in range(idx, len(s)):
                if self.isPali(s, idx, i):
                    part.append(s[idx:i+1])
                    parti(i+1)
                    part.pop()

        parti(0)
        return res