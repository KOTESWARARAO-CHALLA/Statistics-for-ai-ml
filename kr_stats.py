# =====================================================================
#  kr_stats.py  -  Reusable Statistics Helpers
# =====================================================================
def mean(data):
    return sum(data) / len(data)
def median(data):
    data = sorted(data)
    n = len(data)
    mid = n // 2
    if n % 2 == 0:
        return (data[mid - 1] + data[mid]) / 2
    return data[mid]
def mode(data):
    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1
    highest = max(counts.values())
    return [k for k, v in counts.items() if v == highest]