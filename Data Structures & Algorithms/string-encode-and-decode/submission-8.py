class Solution:
    empty = '\u232C'
    separate = '\uFFFC'

    def encode(self, strs):

        prepared = [self.empty if word == '' else word for word in strs]

        joined = self.separate.join(prepared)

        result = [ord(letter) for letter in joined]

        return str(result)[1:-1]


    def decode(self, s):
        if not s:
            return []
        letters = s.split(',')

        joined = ''.join(chr(int(code)) for code in letters)

        words = joined.split(self.separate)

        result = ['' if word == self.empty else word for word in words]

        return result

