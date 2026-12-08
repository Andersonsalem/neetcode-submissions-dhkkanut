class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        car_infos = list(zip(position, speed))
        car_infos.sort(reverse=True)

        
        current_fleet_arrival_time = (target - car_infos[0][0]) / car_infos[0][1]

        fleet_number = 1
        curr_car_id = 1

        while curr_car_id < len(car_infos):

            curr_car_arrival_time = (target - car_infos[curr_car_id][0]) / car_infos[curr_car_id][1]

            if curr_car_arrival_time <= current_fleet_arrival_time:
                curr_car_id += 1
            
            else:
                fleet_number += 1
                current_fleet_arrival_time = curr_car_arrival_time
                curr_car_id += 1
        
        return fleet_number
