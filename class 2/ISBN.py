ISBN = input()

current_sum = 0
star_index = 0
star_weight = 0

for i in range(13):
  if ISBN[i] == '*':
    star_index = i
    if i % 2 == 0:
      star_weight = 1
    else:
      star_weight = 3
    continue
  
  if i % 2 == 0:
    current_sum += int(ISBN[i]) * 1
  else:
    current_sum += int(ISBN[i]) * 3
    
target = (10 - (current_sum % 10)) % 10

if star_weight == 1:
  print(target)
else:
  print((target * 7) % 10)