from collections import Counter
import sys
from typing import List, Tuple, Union

#!/usr/bin/env python3
"""
Median, Mode and Range calculator

Usage:
 - Run without arguments and enter numbers when prompted (separated by spaces or commas).
 - Or pass numbers as command-line arguments:
    python "Median, Mode and range calculator.py" 1 2 3 4 5
"""


Number = Union[int, float]


def parse_numbers(tokens: List[str]) -> List[Number]:
    nums: List[Number] = []
    for t in tokens:
       t = t.strip()
       if not t:
          continue
       # allow comma-separated lists inside a single token
       parts = t.replace(",", " ").split()
       for p in parts:
          try:
             if "." in p:
                nums.append(float(p))
             else:
                nums.append(int(p))
          except ValueError:
             raise ValueError(f"Invalid numeric value: {p!r}")
    return nums


def median(nums: List[Number]) -> float:
    if not nums:
       raise ValueError("No numbers provided")
    s = sorted(nums)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
       return float(s[mid])
    return (s[mid - 1] + s[mid]) / 2.0


def modes(nums: List[Number]) -> Tuple[List[Number], int]:
    """
    Return (list_of_modes, frequency).
    If all values are unique, returns ([], 1).
    """
    if not nums:
       return ([], 0)
    c = Counter(nums)
    most_common = c.most_common()
    max_count = most_common[0][1]
    mode_vals = [val for val, cnt in most_common if cnt == max_count]
    # If every value is unique, convention here is to return empty list to indicate "no mode"
    if max_count == 1:
       return ([], 1)
    return (sorted(mode_vals), max_count)


def value_range(nums: List[Number]) -> Number:
    if not nums:
       raise ValueError("No numbers provided")
    return max(nums) - min(nums)


def format_number(n: Number) -> str:
    # print integers without decimal, floats with up to 10 significant digits trimmed
    if isinstance(n, int):
       return str(n)
    # if it's a float with integer value, format as int-like
    if abs(n - int(n)) < 1e-12:
       return str(int(round(n)))
    return f"{n:.10g}"


def main(argv: List[str]) -> None:
    try:
       if len(argv) > 1:
          tokens = argv[1:]
          nums = parse_numbers(tokens)
       else:
          s = input("Enter numbers (separated by spaces or commas): ").strip()
          if not s:
             print("No input received. Exiting.")
             return
          tokens = s.split()
          nums = parse_numbers(tokens)
    except ValueError as e:
       print(f"Error: {e}")
       return

    try:
       med = median(nums)
       mode_vals, freq = modes(nums)
       rng = value_range(nums)
    except ValueError as e:
       print(f"Error: {e}")
       return

    print("\nResults:")
    print(" Count:", len(nums))
    print(" Mean : ", format_number(sum(nums) / len(nums)))
    print(" Median:", format_number(med))
    if mode_vals:
       print(" Mode :", ", ".join(format_number(v) for v in mode_vals), f"(frequency={freq})")
    else:
       print(" Mode : No mode (all values are unique)")
    print(" Range:", format_number(rng))


if __name__ == "__main__":
    main(sys.argv)