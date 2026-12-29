class Solution(object):
    def commonChars(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """

        common = set.intersection(*map(set, words))
        res = []
        
        for c in common:
            times = min(w.count(c) for w in words)
            res.extend([c] * times)
        
        return res