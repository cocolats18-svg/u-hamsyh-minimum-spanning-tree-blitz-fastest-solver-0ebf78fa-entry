"""Fast minimum spanning tree solver (Kruskal + union-find).

Reads the single graph in /input/<id>.in and writes the MST total weight
(or -1 when disconnected) to /output/<id>.out. Pure standard library.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    name = names[0]
    case_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m == 0:
        answer = -1
    else:
        # Edges as (weight, u, v) triples, built with C-speed slicing so
        # the sort orders by weight first.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            # Find root of u with path halving.
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            # Find root of v with path halving.
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                # Union by size: attach the smaller tree under the larger.
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")
    with open(out_path, "wb") as f:
        f.write(str(answer).encode() + b"\n")


if __name__ == "__main__":
    main()
