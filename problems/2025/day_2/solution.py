import argparse
import re
import math
import numpy as np


class Solution:
    filename_real_input = "real_input.txt"
    filename_test_input = "test_input.txt"

    @staticmethod
    def get_nums(string: str) -> list[int]:
        return list(map(int, re.findall(r"[-+]?\d+", string)))

    def __init__(self, test=False):
        self.filename = self.filename_test_input if test else self.filename_real_input
        self.file = open(self.filename, "r").read()
        self.ranges = [
            tuple(map(int, item.split("-"))) for item in self.file.split(",")
        ]

    @staticmethod
    def is_invalid(num: str, chunk_sizes: list[int]):
        num = str(num)
        for chunk_size in chunk_sizes:
            sub_nums = [num[i : i + chunk_size] for i in range(0, len(num), chunk_size)]
            if len(np.unique(sub_nums)) == 1:
                return True
        return False

    def part1(self):
        def get_half_boundary(n, is_upper=False):
            """Get half boundary for lower (is_upper=False) or upper (is_upper=True) bound"""
            s = str(n)
            num_digits = len(s)

            if num_digits % 2 == 1:  # Odd number of digits
                half = 10 ** (num_digits // 2)
                return half - 1 if is_upper else half
            else:
                first_half = int(s[: num_digits // 2])
                second_half = int(s[num_digits // 2 :])

                if is_upper:
                    return first_half - 1 if first_half > second_half else first_half
                else:
                    return first_half + 1 if first_half < second_half else first_half

        invalid_sum = 0
        for start, end in self.ranges:
            invalid_sum += sum(
                int(str(half) * 2)
                for half in range(
                    get_half_boundary(start),
                    get_half_boundary(end, is_upper=True) + 1,
                )
            )
        return invalid_sum

    def part2(self):
        invalid_ids = []
        for start, end in self.ranges:
            for num in range(start, end + 1):
                chunk_sizes = list(range(1, len(str(num)) // 2 + 1))
                if self.is_invalid(num, chunk_sizes=chunk_sizes):
                    invalid_ids.append(num)
        return sum(invalid_ids)


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Solution file")
    parser.add_argument("-part", required=True, type=int, help="Part (1/2)")
    parser.add_argument("-test", required=True, type=str, help="Test mode (True/False)")
    args = parser.parse_args()
    test = True if args.test in ["True", "true"] else False
    solution = Solution(test=test)
    result = solution.part1() if args.part == 1 else solution.part2()
