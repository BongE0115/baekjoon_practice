a,b = map(int,input().split())

def gcd(x,y):
  while y:
    x,y = y,x%y
  return x

gcd_ab = gcd(a,b)
lcm_ab = a*b//gcd_ab
print(gcd_ab)
print(lcm_ab)