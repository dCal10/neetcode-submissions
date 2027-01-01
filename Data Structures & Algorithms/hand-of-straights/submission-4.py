class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        hand.sort()
        counts = {}
        for val in hand:
            if val not in counts:
                counts[val] = 1
            else:
                counts[val] += 1
        for _ in range (n // groupSize):
            first = next(iter(counts))
            for i in range (0, groupSize):
                if (first + i) not in counts:
                    return False
                counts[first + i] -= 1
                if counts[first + i] == 0:
                    del counts[first + i]
        return True

        