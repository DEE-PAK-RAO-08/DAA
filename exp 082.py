a = [3,1,2,4]; MOD = 10**9+7
s, st = 0, [-1]
a.append(0)
for i, x in enumerate(a):
    while st[-1] != -1 and a[st[-1]] >= x:
        idx = st.pop()
        s = (s + a[idx] * (i - idx) * (idx - st[-1])) % MOD
    st.append(i)
print(s)
