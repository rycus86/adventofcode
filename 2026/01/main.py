from shared.utils import *


class Day01(Solution):
    items: list[int]

    def setup(self):
        counters = defaultdict(int)
        for line in self.input_lines():
            counters[int(line)] += 1
        self.items = [i[0] for i in sorted(counters.items(), key=lambda i: i[1])]

    def part_1(self):
        return var_mul(*self.items[-3:])

    def part_2(self):
        return var_mul(*self.items[:3])


Day01(__file__).solve()
