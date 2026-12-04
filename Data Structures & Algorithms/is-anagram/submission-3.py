class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lettersS = {}
        for letter in s:
            if letter not in lettersS:
                lettersS[letter] = 1
            else:
                lettersS[letter] += 1
        
        lettersT = {}
        for letter in t:
            if letter not in lettersT:
                lettersT[letter] = 1
            else:
                lettersT[letter] += 1
        
        for key in lettersS.keys():
            if key not in lettersT.keys() or lettersS[key] != lettersT[key] or len(lettersS) != len(lettersT):
                return False
        
        return True

        