class Solution(object):
    def bestHand(self, ranks, suits):
        """
        :type ranks: List[int]
        :type suits: List[str]
        :rtype: str
        """
        
        if len(set(suits)) == 1:
            return "Flush"
        
        max_count = 0
        for card in set(ranks):
            max_count = max(max_count, ranks.count(card))
        
        if max_count >= 3:
            return "Three of a Kind"
        elif max_count == 2:
            return "Pair"
        else:
            return "High Card"