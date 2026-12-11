class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        
        s_to_t = {}
        t_to_s = {}
        for l1, l2 in zip(s, t):
            if l1 in s_to_t and s_to_t[l1] != l2:
                return False
            elif l2 in t_to_s and t_to_s[l2] != l1:
                return False

            s_to_t[l1] = l2
            t_to_s[l2] = l1

        return True