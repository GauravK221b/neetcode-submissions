class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_mapS = {}
        hash_mapT = {}

        for ch in s:
            hash_mapS[ch] = hash_mapS.get(ch, 0) + 1
        for ch in t:
            hash_mapT[ch] = hash_mapT.get(ch, 0) + 1
        
        return hash_mapS == hash_mapT
