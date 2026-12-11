from bisect import bisect_left as b
import glob
f, = glob.glob('/input/*.in')
d = open(f).read().split()
o = []
p = 1
for _ in range(int(d[0])):
    n = int(d[p])
    t = []
    for x in map(int, d[p+1:p+1+n]):
        i = b(t, x)
        t[i:i+1] = x,
    p += n + 1
    o.append(len(t))
open(f.replace('/input/', '/output/')[:-3] + '.out', 'w').write('\n'.join(map(str, o)) + '\n')
