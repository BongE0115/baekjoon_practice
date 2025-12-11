scale = list(map(int, input().split()))

is_accening = True
is_decening = True

for i in range(len(scale)-1):
    if scale[i] < scale[i+1]:
        is_decening = False
    elif scale[i] > scale[i+1]:
        is_accening = False

if is_accening:
  print("ascending")
elif is_decening:
  print("descending")
else:
  print("mixed")