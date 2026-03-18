a = [64, 25, 12, 22, 11]
for i in range(len(a)):
    s = False
    for j in range(len(a)-i-1):
        if a[j] > a[j+1]: a[j], a[j+1], s = a[j+1], a[j], True
    if not s: break
print(a)
