class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = list(zip(position, speed))
        fleets.sort(reverse=True)
        res = 1
        prevTime = (target - fleets[0][0]) / fleets[0][1]
        for i in range(1, len(fleets)):
            currTime = (target - fleets[i][0]) / fleets[i][1]
            if currTime > prevTime:
                res += 1
                prevTime = currTime
        return res 