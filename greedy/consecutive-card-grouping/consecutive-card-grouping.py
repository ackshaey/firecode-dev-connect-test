# Consecutive Card Grouping (Greedy, Medium)
# https://firecode.io/problems/py/consecutive-card-grouping?ref=gh

from typing import List
from collections import Counter

class Solution:
    def is_n_straight_hand(self, hand: List[int], group_size: int) -> bool:
        if len(hand) % group_size != 0:
            return False
        count = Counter(hand)
        for card in sorted(hand):
            if count[card] > 0:
                for value in range(card, card + group_size):
                    if count[value] == 0:
                        return False
                    count[value] -= 1
        return True
