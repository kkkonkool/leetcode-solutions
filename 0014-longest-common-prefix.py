class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """

        res = []
        for char in zip(*strs):
            if len(set(char)) == 1:
                res.append(char[0])
            else:
                break
        return "".join(res)