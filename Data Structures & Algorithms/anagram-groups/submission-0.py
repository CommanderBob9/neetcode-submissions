class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            count = [0] * 26
            for letter in word:
                count[ord(letter) - ord("a")] += 1

            if tuple(count) not in anagrams:
                anagrams[tuple(count)] = []
            anagrams[tuple(count)].append(word)
            
        return list(anagrams.values())





        

        