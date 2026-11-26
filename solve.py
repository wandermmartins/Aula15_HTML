import itertools

combs = [q for q in itertools.product(range(11), repeat=4) if sum(q) == 10]

for a in combs:
    for b in combs:
        if any(a[c] + b[c] > 10 for c in range(4)):
            continue
        for c in combs:
            if any(a[i] + b[i] + c[i] > 10 for i in range(4)):
                continue
            for d in combs:
                rows = (a, b, c, d)
                vals = [x for r in rows for x in r]
                if vals.count(0) > 1:
                    continue
                if not all(sum(rows[r][k] for r in range(4)) == 10 for k in range(4)):
                    continue
                if sum(rows[i][i] for i in range(4)) != 10:
                    continue
                if sum(rows[i][3-i] for i in range(4)) != 10:
                    continue
                print(rows)
                raise SystemExit
