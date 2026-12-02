class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        res = [0]

        for i in range(len(position)):
            car = (position[i], speed[i])
            cars.append(car)

        cars = sorted(cars)
        cars = cars[::-1]

        for element in cars:
            time = (target - element[0]) / element[1]

            if time <= res[-1]:
                pass
            else:
                res.append(time)

        return len(res) - 1