a = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
for i in range(1, len(a)):
    k, j = a[i], i-1
    while j >= 0 and k < a[j]: a[j+1] = a[j]; j -= 1
    a[j+1] = k
print(a)
