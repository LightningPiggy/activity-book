#!/usr/bin/env python3
"""Moves an MP4's moov box (its index) in front of its media, so a web page can start playing it before the whole
file has arrived ("fast start"). The media isn't touched: only the chunk offsets (stco/co64) move by the size of
moov. Run after cover.py, which needs moov at the end.

    python3 video/faststart.py IN.mp4 OUT.mp4
"""
import struct
import sys

CONTAINERS = {b"moov", b"trak", b"mdia", b"minf", b"stbl"}


def boxes(data, start, end):
    """(type, offset, size, header size) of each box in data[start:end]."""
    out, i = [], start
    while i < end:
        size, kind = struct.unpack(">I4s", data[i:i + 8])
        head = 8
        if size == 1:
            size, head = struct.unpack(">Q", data[i + 8:i + 16])[0], 16
        elif size == 0:
            size = end - i
        out.append((kind, i, size, head))
        i += size
    return out


def shift_offsets(moov, start, end, by):
    for kind, off, size, head in boxes(moov, start, end):
        if kind in CONTAINERS:
            shift_offsets(moov, off + head, off + size, by)
        elif kind in (b"stco", b"co64"):
            n = struct.unpack(">I", moov[off + head + 4:off + head + 8])[0]
            fmt, w = (">I", 4) if kind == b"stco" else (">Q", 8)
            p = off + head + 8
            for k in range(n):
                v = struct.unpack(fmt, moov[p + k * w:p + (k + 1) * w])[0] + by
                if kind == b"stco" and v > 0xFFFFFFFF:
                    sys.exit("offsets no longer fit in stco; not changed")
                moov[p + k * w:p + (k + 1) * w] = struct.pack(fmt, v)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    data = open(src, "rb").read()
    top = boxes(data, 0, len(data))
    kinds = [b[0] for b in top]
    if b"moov" not in kinds or b"mdat" not in kinds:
        sys.exit("no moov or mdat box; not changed")
    if kinds.index(b"moov") < kinds.index(b"mdat"):
        sys.exit("moov is already in front of the media; not changed")
    _, m0, msize, _ = top[kinds.index(b"moov")]
    moov = bytearray(data[m0:m0 + msize])
    shift_offsets(moov, 0, msize, msize)
    with open(dst, "wb") as f:
        for kind, off, size, _ in top:
            if kind == b"moov":
                continue
            if kind == b"mdat":
                f.write(moov)
            f.write(data[off:off + size])
    print(f"{dst}: moov ({msize:,} bytes) moved in front of the media")


if __name__ == "__main__":
    main()
