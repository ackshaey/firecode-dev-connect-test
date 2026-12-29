# Bus Routes (Graph traversal, Medium)
# https://firecode.io/problems/py/bus-routes?ref=gh

from typing import List
from collections import deque

class Solution:
    def num_buses_to_destination(self, routes: List[List[int]], source: int, target: int) -> int:
        if source == target:
            return 0
        buses_at = {}
        for bus, stops in enumerate(routes):
            for stop in stops:
                buses_at.setdefault(stop, []).append(bus)
        queue = deque([(source, 0)])
        seen_stops, seen_buses = {source}, set()
        while queue:
            stop, count = queue.popleft()
            for bus in buses_at.get(stop, []):
                if bus in seen_buses:
                    continue
                seen_buses.add(bus)
                for next_stop in routes[bus]:
                    if next_stop == target:
                        return count + 1
                    if next_stop not in seen_stops:
                        seen_stops.add(next_stop)
                        queue.append((next_stop, count + 1))
        return -1
