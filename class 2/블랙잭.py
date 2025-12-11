from itertools import combinations

N, M = map(int,input().split())
card_nums = list(map(int, input().split()))
result = 0

for card_comb in combinations(card_nums, 3):
    total = sum(card_comb)
    if result < total <= M:
        result = total
        
print(result)