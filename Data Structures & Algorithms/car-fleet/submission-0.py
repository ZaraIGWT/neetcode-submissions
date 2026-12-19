class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        my_tuples = [(position[i], speed[i]) for i in range(len(position))]
        my_tuples.sort(reverse=True)
        stack = []
        for pair in my_tuples:
            fleet_time = (target - pair[0])/pair[1]
            if stack and fleet_time <= stack[-1]:
                continue
            stack.append(fleet_time)
        return len(stack) 


        