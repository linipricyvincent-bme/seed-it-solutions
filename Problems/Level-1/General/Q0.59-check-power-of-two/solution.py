"""
Problem: Q0.59 - Check Power of Two
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-20
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    # Write your solution here
  n = int(input())

  if n > 0 and (n & (n - 1)) == 0:
     print("YES")
  else:
     print("NO")

if __name__ == '__main__':
    main()
