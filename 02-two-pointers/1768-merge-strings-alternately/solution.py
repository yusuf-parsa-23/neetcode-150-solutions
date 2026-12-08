class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        list1 = []
        list2 = []

        for c in word1:
            list1.append(c)
        
        for c in word2:
            list2.append(c)

        length = max(len(word1),len(word2))

        s = ""

        for i in range(length):
            if i < len(list1):
                s += list1[i]
            
            if i < len(list2):
                s += list2[i]
        
        return s
