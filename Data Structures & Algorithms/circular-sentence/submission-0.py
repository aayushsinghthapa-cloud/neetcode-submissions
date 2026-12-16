class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        words = sentence.split()
        length = len(words)

        for i in range(length):
            if words[i][-1] != words[(i + 1) % length][0]:
                return False

        return True
