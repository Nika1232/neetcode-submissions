class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        unique = []
        for main_word in words:
            for word in words:
                if main_word == word:
                    continue

                if main_word in word:
                    unique.append(main_word)
                    break

        return unique