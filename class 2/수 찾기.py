import sys
input = sys.stdin.readline

N = int(input())
A = set(map(int, input().split()))
M = int(input())

find_numbers = list(map(int,input().split()))

for i in find_numbers:
  if i in A:
    print(1)
  else :
    print(0)