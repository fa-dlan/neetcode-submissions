class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = sorted(list(zip(position, speed)), key=lambda car: car[0], reverse=True)
        times = []
        for pos, spd in fleets:
            times.append((target - pos) / spd)

        highest = 0
        counter = 0
        for t in times:
            if t > highest:
                highest = t
                counter += 1
        return counter