import re, glob
file, = glob.glob('/input/*')
out = open('/out' + file[3:-2] + 'out', 'w')
for rows in re.split('\d.*\n', open(file).read())[2:]:
    input = rows.find('\n') + 1
    rows += '\n' * len(rows)
    queue = [rows.find('E')]
    dist = [0] * len(rows)
    for node in queue:
      for nxt in node + 1, node + input, node - input, node - 1:
        if not dist[nxt] and rows[nxt] > '#':
          dist[nxt] = dist[node] + 1
          queue.append(nxt)
    print(dist[rows.find('S')] or -1, file=out)
