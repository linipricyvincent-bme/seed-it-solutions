"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-26
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    # Write your solution here
  s=input()
  freq={}
  for ch in s:
      if not ch. isspace():
          freq[ch]=freq.get(ch, 0)+1
  max_char=max(freq, key=freq.get)
  print(max_char+":"+str(freq[max_char]))
if __name__ == '__main__':
    main()
