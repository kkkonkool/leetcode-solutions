class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """

        common = set(nums1) & set(nums2)
        res = []
        
        for x in common:
            times = min(nums1.count(x), nums2.count(x))
            res.extend([x] * times) 
        return res