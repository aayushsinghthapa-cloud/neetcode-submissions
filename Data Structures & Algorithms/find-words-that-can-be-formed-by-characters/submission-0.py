class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        char_count = {}

        for ch in chars:
            char_count[ch] = char_count.get(ch, 0) + 1

        total = 0

        for word in words:
            word_count = {}

            for ch in word:
                word_count[ch] = word_count.get(ch, 0) + 1

            good = True

            for ch in word_count:
                if word_count[ch] > char_count.get(ch, 0):
                    good = False
                    break

            if good:
                total += len(word)

        return total