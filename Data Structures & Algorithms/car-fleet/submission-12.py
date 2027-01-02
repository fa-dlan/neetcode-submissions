class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = sorted(list(zip(position, speed)), key=lambda car: car[0], reverse=True)
        highest = 0
        counter = 0
        for pos, spd in fleets:
            t = (target - pos) / spd
            if t > highest:
                highest = t
                counter += 1
        return counter