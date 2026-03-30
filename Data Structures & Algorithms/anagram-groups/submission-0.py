def isAnagram(s, t):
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

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        rList = []
        dnr = []
        for i in range(0, len(strs)):
            if strs[i] in dnr:
                continue
            toAdd = [strs[i]]
            for j in range(0, len(strs)):
                if isAnagram(strs[i], strs[j]) and i != j:
                    toAdd.append(strs[j])
                    dnr.append(strs[j])
            rList.append(toAdd)
        return rList       
                

