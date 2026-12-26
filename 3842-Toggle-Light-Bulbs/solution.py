class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbset = set()
        for b in bulbs:
            if b not in bulbset:
                bulbset.add(b)
            else:
                bulbset.remove(b)
        return sorted(list(bulbset))