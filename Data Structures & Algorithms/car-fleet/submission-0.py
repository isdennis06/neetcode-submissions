class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Pair up position and speed, sort by position descending (closest to target first)
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        slowest_time = 0  # arrival time of the fleet directly ahead

        for pos, spd in cars:
            time = (target - pos) / spd
            # If this car takes longer than the fleet ahead, it can't catch up
            if time > slowest_time:
                fleets += 1
                slowest_time = time

        return fleets