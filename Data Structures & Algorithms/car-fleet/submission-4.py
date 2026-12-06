class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
            time = [0.0] * target

            for p, s in zip(position, speed):
                time[p] = (target - p) / s

            fleets = 0
            max_time = 0.0

            for t in reversed(time):
                if t > max_time:
                    fleets += 1
                    max_time = t

            return fleets