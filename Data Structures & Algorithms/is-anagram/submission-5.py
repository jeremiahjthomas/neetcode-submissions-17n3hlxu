class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sd = {}
        td = {}
        for i in range(0, len(s)):
            if s[i] not in sd:
                sd[s[i]] = 1
            else:
                sd[s[i]] +=1
            if t[i] not in td:
                td[t[i]] = 1
            else:
                td[t[i]] +=1
        return sd == td
        # for key in sd:
        #     try:
        #         if sd[key] != td[key]:
        #             return False
        #     except:
        #         return False
        # return True