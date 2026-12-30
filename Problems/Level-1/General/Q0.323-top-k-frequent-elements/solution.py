"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
from collections import Counter
def main():
    n = int(input())
    nums = list(map(int, input().split()))
    k = int(input())
    freq = Counter(nums)
    result = freq.most_common(k)
    for num, count in result:
        print(num, end=" ")
if __name__ == '__main__':
    main()
