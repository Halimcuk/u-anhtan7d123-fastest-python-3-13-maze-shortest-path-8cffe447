import os
import sys

# Byte values after translation: open cell 0, visited-from-S 1,
# visited-from-E 2, wall 35 ('#', also used for all padding).
_TABLE = bytes.maketrans(b"\n.SE", b"#\x00\x01\x02")


def solve(chunk):
    nl = chunk.find(b"\n")
    cols = len(chunk) if nl < 0 else nl
    s = chunk.find(b"S")
    e = chunk.find(b"E")
    if b"#" not in chunk:
        stride = cols + 1
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)
    # Padded grid with stride cols+1: the translated newline at the end of
    # each row becomes a wall, one wall row is added above and below, so
    # all four neighbours of any cell exist and never wrap to another row.
    stride = cols + 1
    grid = bytearray(b"#" * stride)
    grid += chunk.translate(_TABLE)
    grid += b"#" * (stride + 1)
    fa = [s + stride]
    fb = [e + stride]
    da = 0
    db = 0
    g = grid
    st = stride
    # Bidirectional BFS, one whole level at a time, smaller frontier first.
    # The two visited sets are always disjoint (a cell joining the second
    # set would have been seen as contact when generated), and they hold
    # exactly the cells within da of S and within db of E. So no S-E path
    # can be shorter than da+db+1, and the first contact found while
    # expanding a level gives a path of exactly da+db+1: optimal.
    # A one-cell frontier (long corridor) is walked cell by cell without
    # allocating a list per level, capped so the other side still gets its
    # turn: at most 256 steps, and never more than 64 levels ahead of the
    # other side when that frontier is also a single cell.
    while fa and fb:
        if len(fa) < len(fb) or (len(fa) == len(fb) and da <= db):
            if len(fa) == 1:
                i = fa[0]
                limit = db - da + 64 if len(fb) == 1 else 256
                for _ in range(limit if limit > 0 else 1):
                    cnt = 0
                    first = second = third = fourth = -1
                    n = i - 1
                    v = g[n]
                    if not v:
                        g[n] = 1
                        cnt = 1
                        first = n
                    elif v == 2:
                        return da + db + 1
                    n = i + 1
                    v = g[n]
                    if not v:
                        g[n] = 1
                        cnt += 1
                        if cnt == 1:
                            first = n
                        elif cnt == 2:
                            second = n
                        elif cnt == 3:
                            third = n
                        else:
                            fourth = n
                    elif v == 2:
                        return da + db + 1
                    n = i - st
                    v = g[n]
                    if not v:
                        g[n] = 1
                        cnt += 1
                        if cnt == 1:
                            first = n
                        elif cnt == 2:
                            second = n
                        elif cnt == 3:
                            third = n
                        else:
                            fourth = n
                    elif v == 2:
                        return da + db + 1
                    n = i + st
                    v = g[n]
                    if not v:
                        g[n] = 1
                        cnt += 1
                        if cnt == 1:
                            first = n
                        elif cnt == 2:
                            second = n
                        elif cnt == 3:
                            third = n
                        else:
                            fourth = n
                    elif v == 2:
                        return da + db + 1
                    da += 1
                    if cnt == 1:
                        i = first
                    elif cnt == 0:
                        return -1
                    else:
                        fa = [first, second] if cnt == 2 else [first, second, third] if cnt == 3 else [first, second, third, fourth]
                        break
                else:
                    fa = [i]
                continue
            nxt = []
            append = nxt.append
            for i in fa:
                n = i - 1
                v = g[n]
                if not v:
                    g[n] = 1
                    append(n)
                elif v == 2:
                    return da + db + 1
                n = i + 1
                v = g[n]
                if not v:
                    g[n] = 1
                    append(n)
                elif v == 2:
                    return da + db + 1
                n = i - st
                v = g[n]
                if not v:
                    g[n] = 1
                    append(n)
                elif v == 2:
                    return da + db + 1
                n = i + st
                v = g[n]
                if not v:
                    g[n] = 1
                    append(n)
                elif v == 2:
                    return da + db + 1
            fa = nxt
            da += 1
        else:
            if len(fb) == 1:
                i = fb[0]
                limit = da - db + 64 if len(fa) == 1 else 256
                for _ in range(limit if limit > 0 else 1):
                    cnt = 0
                    first = second = third = fourth = -1
                    n = i - 1
                    v = g[n]
                    if not v:
                        g[n] = 2
                        cnt = 1
                        first = n
                    elif v == 1:
                        return da + db + 1
                    n = i + 1
                    v = g[n]
                    if not v:
                        g[n] = 2
                        cnt += 1
                        if cnt == 1:
                            first = n
                        elif cnt == 2:
                            second = n
                        elif cnt == 3:
                            third = n
                        else:
                            fourth = n
                    elif v == 1:
                        return da + db + 1
                    n = i - st
                    v = g[n]
                    if not v:
                        g[n] = 2
                        cnt += 1
                        if cnt == 1:
                            first = n
                        elif cnt == 2:
                            second = n
                        elif cnt == 3:
                            third = n
                        else:
                            fourth = n
                    elif v == 1:
                        return da + db + 1
                    n = i + st
                    v = g[n]
                    if not v:
                        g[n] = 2
                        cnt += 1
                        if cnt == 1:
                            first = n
                        elif cnt == 2:
                            second = n
                        elif cnt == 3:
                            third = n
                        else:
                            fourth = n
                    elif v == 1:
                        return da + db + 1
                    db += 1
                    if cnt == 1:
                        i = first
                    elif cnt == 0:
                        return -1
                    else:
                        fb = [first, second] if cnt == 2 else [first, second, third] if cnt == 3 else [first, second, third, fourth]
                        break
                else:
                    fb = [i]
                continue
            nxt = []
            append = nxt.append
            for i in fb:
                n = i - 1
                v = g[n]
                if not v:
                    g[n] = 2
                    append(n)
                elif v == 1:
                    return da + db + 1
                n = i + 1
                v = g[n]
                if not v:
                    g[n] = 2
                    append(n)
                elif v == 1:
                    return da + db + 1
                n = i - st
                v = g[n]
                if not v:
                    g[n] = 2
                    append(n)
                elif v == 1:
                    return da + db + 1
                n = i + st
                v = g[n]
                if not v:
                    g[n] = 2
                    append(n)
                elif v == 1:
                    return da + db + 1
            fb = nxt
            db += 1
    return -1


def main():
    argv = sys.argv
    if len(argv) > 2:
        in_path, out_path = argv[1], argv[2]
    else:
        name = os.listdir("/input")[0]
        in_path = "/input/" + name
        out_path = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    with open(in_path, "rb") as fh:
        data = fh.read()
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n")
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n") if chunk.strip()]
    with open(out_path, "wb") as fh:
        fh.write(("\n".join(answers) + "\n").encode())


main()
