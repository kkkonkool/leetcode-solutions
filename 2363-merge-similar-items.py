class Solution(object):
    def mergeSimilarItems(self, items1, items2):
        """
        :type items1: List[List[int]]
        :type items2: List[List[int]]
        :rtype: List[List[int]]
        """

        items1.extend(items2)
        items = sorted(items1)

        slow = 0
        fast = 1
        while fast < len(items):
            if items[slow][0] == items[fast][0]:
                items[slow][1] = items[slow][1] + items[fast][1]
            else:
                items[slow + 1] = items[fast]
                slow += 1
            fast += 1
            
        return items[:slow + 1]