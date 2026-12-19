class Solution:

    def encode(self, strs):

        prepared = ['\u232C' if word == '' else word for word in strs]

        joined = '\uFFFC'.join(prepared)

        result = [ord(letter) for letter in joined]

        return str(result)[1:-1]


    def decode(self, s):
        if not s:
            return []
        letters = s.split(',')

        joined = ''.join(chr(int(code)) for code in letters)

        words = joined.split('\uFFFC')

        result = ['' if word == '\u232C' else word for word in words]

        return result

