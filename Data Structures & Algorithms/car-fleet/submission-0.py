class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        pairs = sorted(zip(position, speed), 
                        reverse=True, key=lambda x: x[0])
        curr_fleet_time = None
        ans = 0
        for p, s in pairs:
            t = (target - p) / s
            if curr_fleet_time is None or t > curr_fleet_time:
                curr_fleet_time = t
                ans += 1
            
        return ans


        