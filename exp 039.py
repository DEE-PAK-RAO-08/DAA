m = {'110':'a', '10':'b', '0':'c', '111':'d'}
s, c, r = '1101100111110', '', ''
for x in s:
    c += x
    if c in m: r += m[c]; c = ''
print(r)
