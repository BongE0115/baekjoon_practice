A, B, V = map(int, input().split())

day = (V -B) // (A - B)
if (V - B) % (A - B) != 0:
  day += 1
print(day)












# 이렇게 하면 시간초과 남
# day = 0
# while True:
#   day += 1
#   V -= A
#   if V <= 0:
#     print(day)
#     break
#   V += B
