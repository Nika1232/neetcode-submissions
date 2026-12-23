class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        letters = []
        copy = list(s)
        counter = 0
        for letter in t:
            if letter in copy and letter == s[counter]:
                letters.append(letter)
                copy.remove(letter)
                counter += 1
        if letters == list(s):
            return True
        return False
        