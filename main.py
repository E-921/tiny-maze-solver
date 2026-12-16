import os
import re
out = open('/output/' + os.listdir('/input')[0][:-2] + 'out', 'w')
for t in re.split('\d+ \d+', open('/input/' + os.listdir('/input')[0]).read())[1:]:
  t += '\n' * t.find('\n', 1)
  dist = {t.find('E'): 0}
  queue = list(dist)
  for i in queue:
    for node in i - t.find('\n', 1), i + t.find('\n', 1), i - 1, i + 1:
      if node not in dist and t[node] > '#':
        dist[node] = dist[i] + 1
        queue.append(node)
  print(dist.get(t.find('S'), -1), file=out)