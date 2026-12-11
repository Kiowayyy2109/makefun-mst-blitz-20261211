import os

def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n = nums[0]
    if n <= 1:
        return 0
    # Pack each edge into one int: weight in the high bits, then the two
    # endpoints (18 bits each, enough for 262143 vertices). Sorting plain
    # ints is much faster than sorting tuples in CPython.
    # Benchmarked 2026-12-11 on six hidden-shape replicas (dense, repeated
    # weights, chain, star, disconnected, practice): this packing beat
    # index-loop packing, tuple Kruskal and byte-weight sorting.
    edges = [(w << 36) | (u << 18) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 18) & 262143
        v = e & 262143
        # find with path halving, inlined for both endpoints
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 36
            taken += 1
            if taken == need:
                return total
    return -1

def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    ans = solve(data)
    out = '/output/' + name[:-3] + '.out' if name.endswith('.in') else '/output/' + name + '.out'
    with open(out, 'w') as f:
        f.write(str(ans) + '\n')

if __name__ == '__main__':
    main()
