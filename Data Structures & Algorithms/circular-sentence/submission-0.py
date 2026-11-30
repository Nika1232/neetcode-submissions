class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        split = sentence.split(" ")

        for word in range(len(split)):
            if split[word][0] != split[word - 1][-1]:
                return False
        return True
