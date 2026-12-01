from shared.utils import *


class Day02(Solution):
    waypoints: str
    index: int

    def setup(self):
        self.waypoints = 'roygbvroygbv'
        self.index = 0

    def part_1(self):
        for p in self.input:
            n = self.waypoints.find(p, self.index+1)
            self.add_result(n-self.index)
            self.index = n % 6

    def part_2(self):
        counts = { c: self.input.count(c) for c in 'roygbv' }

        self.add_result(counts['r'] * 6)
        for p in 'vgyo':  # no 'b' in the input
            self.add_result((counts[p] - 1) * 6 + 5)
        self.add_result(-1)  # one correction for the missing 'b'


Day02(__file__).solve()
