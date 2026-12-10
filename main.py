import glob, os, bisect

p = glob.glob('/input/*')[0]
d = list(map(int, open(p).read().split()))
i = 1
o = []
b = bisect.bisect_left
for _ in range(d[0]):
    n = d[i]; i += 1
    t = []
    for x in d[i:i + n]:
        j = b(t, x)
        if j == len(t):
            t.append(x)
        else:
            t[j] = x
    o.append(len(t)); i += n
open('/output/' + os.path.basename(p)[:-3] + '.out', 'w').write('\n'.join(map(str, o)))
