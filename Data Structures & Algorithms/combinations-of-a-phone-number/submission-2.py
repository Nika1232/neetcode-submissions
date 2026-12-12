class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        combination = ['']
        phone_letters = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }

        if len(digits) == 1:
            return list(phone_letters[digits])

        for digit in digits:
            comb = []
            for letter1 in combination:
                for letter2 in phone_letters[digit]:
                    comb.append(letter1+letter2)
            combination = comb
        return combination