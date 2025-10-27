from typing import List

class Solver:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        unvisited = float('inf')

        min_costs = [unvisited] * n
        min_costs[src] = 0

        for _ in range(k + 1):
            temp_costs = min_costs.copy()
            for scity, dcity, price in flights:
                if min_costs[scity] == unvisited:
                    continue
                new_cost = min_costs[scity] + price
                if new_cost < temp_costs[dcity]:
                    temp_costs[dcity] = new_cost
            min_costs = temp_costs
           

        if min_costs[dst] == unvisited:
            return -1

        return min_costs[dst]