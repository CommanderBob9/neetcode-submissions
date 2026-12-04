class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        for word in strs:
            s = [0] * 26
            for letter in word:
                index = ord(letter) % 26
                s[index] += 1
            if tuple(s) not in freq:
                freq[tuple(s)] = [word]
            else:
                freq[tuple(s)].append(word)
        return list(freq.values())
        