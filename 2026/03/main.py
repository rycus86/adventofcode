from shared.utils import *


class Day03(Solution):
    grid: Grid

    def setup(self):
        self.grid = self.input_grid()

    def part_1(self):
        for x, y in self.grid.locate_all('#'):
            for x1 in range(x + 1, self.grid.width):
                d = x1 - x
                if (y + d < self.grid.height and
                        self.grid.get(x + d, y) == '#' and
                        self.grid.get(x + d, y + d) == '#' and
                        self.grid.get(x, y + d) == '#'):
                    self.add_result()

    def part_2(self):
        for x, y in self.grid.locate_all('#'):
            for x1 in range(x+1, self.grid.width):
                for y1 in range(y, self.grid.height):
                    if (x, y) == (x1, y1):
                        continue

                    if self.tree_at(x1, y1) != '#':
                        continue

                    dx, dy = x1 - x, y1 - y
                    if self.tree_at(x-dy, y+dx) != '#':
                        continue
                    if self.tree_at(x-dy+dx, y+dx+dy) != '#':
                        continue
                    self.add_result()

    def tree_at(self, x, y):
        if 0 <= x < self.grid.width and 0 <= y < self.grid.height:
            return self.grid.get(x, y)
        else:
            return ''


Day03(__file__).solve()
