import json
import re
from collections import Counter
from pathlib import Path

log = Path("log-report/environment/access.log")
paths, ips, total = Counter(), set(), 0
for line in log.read_text().splitlines():
    line = line.strip()
    if not line:
        continue
    total += 1
    ips.add(line.split()[0])
    m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
    if m:
        paths[m.group(1)] += 1

report = {
    "total_requests": total,
    "unique_ips": len(ips),
    "top_path": paths.most_common(1)[0][0],
}
print(report)
print("path counts:", dict(paths))
assert report == {"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
print("OK")
