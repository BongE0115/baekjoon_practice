N = int(input())
size = list(map(int, input().split()))
T, P = map(int, input().split())

total = 0

for i in size :
  if i == 0:
    continue
  
  bundle = i // T
  remainder = i % T
  
  if remainder > 0:
    total += bundle + 1
  else:
    total += bundle
    
pen_bundel = N // P
pen_single = N % P

print(total)
print(pen_bundel, pen_single)