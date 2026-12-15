class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """

        setnums1 = set(nums1)
        setnums2 = set(nums2)

        for x in setnums1 & setnums2:
            setnums1.remove(x)
            setnums2.remove(x)
        
        return [list(setnums1), list(setnums2)]