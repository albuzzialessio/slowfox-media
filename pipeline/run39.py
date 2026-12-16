import sys, re, inspect
import numpy as np
import compose3
src = inspect.getsource(compose3.align)
# sostituisce la scelta automatica dei confini con confini fissi (da trascrizione con timestamp)
BOUND = [(2.9,3.6),(5.1,5.6),(10.2,10.5),(11.9,12.2),(15.9,16.2),(19.1,19.4),(21.4,21.6),(29.0,29.9),(33.4,34.2),(37.9,39.0)]
start = src.index("    used = []; last = -1")
end = src.index("    times = []; inner = []")
new = "    used = []\n    for (ba, bb) in BOUND:\n        j = min(range(len(sils)), key=lambda i: abs((sils[i][0]+sils[i][1])/2 - (ba+bb)/2))\n        used.append((sils[j][0], sils[j][1], j))\n"
src2 = src[:start] + new + src[end:]
ns = dict(compose3.__dict__); ns['BOUND'] = BOUND
exec(src2, ns); compose3.align = ns['align']
import make_episode
make_episode.main(sys.argv[1], sys.argv[2])
