class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        unique = []
        for main_word in range(len(words)):
            for word in range(len(words)):
                if main_word == word:
                    continue

                if words[main_word] in words[word]:
                    unique.append(words[main_word])
                    break

        return unique