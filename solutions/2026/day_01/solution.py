# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/1

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2026
    _day = 1

    # @answer(1234)
    def part_1(self) -> int:
        unique_values = set(self.input)
        occurence = { value : self.input.count(value) for value in unique_values}
        most_common_values= { k: v for k, v in sorted(list(occurence.items()),reverse=True,key=lambda item:item[1])[:3]}
        result = 1
        for k,v in most_common_values.items():
            result = result * int(k)
        return result
            

        

    # @answer(1234)
    def part_2(self) -> int:
        unique_values = set(self.input)
        occurence = { value : self.input.count(value) for value in unique_values}
        most_common_values= { k: v for k, v in sorted(list(occurence.items()),reverse=False,key=lambda item:item[1])[:3]}
        print(most_common_values)
        result = 1
        for k,v in most_common_values.items():
            result = result * int(k)
        return result

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
