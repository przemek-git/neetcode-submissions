class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = list(zip(position, speed))
        fleets.sort(reverse=True)
        stack = []
        for p, s in fleets:
            arrival = (target - p) / s
            if stack and arrival <= stack[-1]:
                continue
            else:
                stack.append(arrival)
        return len(stack)