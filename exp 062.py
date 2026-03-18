a = [5,7,3,4,9,12,6,2]
mn, mx = a[0], a[0]
for x in a:
    if x < mn: mn = x
    if x > mx: mx = x
print(f"Min = {mn}, Max = {mx}")
