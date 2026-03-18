s, r = "babad", ""
for i in range(len(s)):
    for j in range(i, len(s)):
        t = s[i:j+1]
        if t == t[::-1] and len(t) > len(r): r = t
print(r)
