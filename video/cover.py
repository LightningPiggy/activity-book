#!/usr/bin/env python3
"""Puts a cover picture into an MP4 as its artwork (an iTunes-style 'covr' box in moov/udta/meta/ilst), which players,
the Photos app and many uploads show for the video. mux.swift's MP4 keeps its moov box at the end of the file, so the
new box goes there and no media data moves; a file with moov before its media is refused rather than rewritten.

    python3 video/cover.py "../Lightning Piggy - Colour, Puzzle & Learn intro.mp4" video/work/thumbnail.jpg
"""
import struct, sys


def box(kind, payload):
    return struct.pack(">I4s", 8 + len(payload), kind) + payload


def children(data, start, end):
    i = start
    while i < end:
        size, kind = struct.unpack(">I4s", data[i:i + 8])
        head = 8
        if size == 1:
            size, head = struct.unpack(">Q", data[i + 8:i + 16])[0], 16
        elif size == 0:
            size = end - i
        yield kind, i, size, head
        i += size


def main(mp4, picture):
    data = bytearray(open(mp4, "rb").read())
    pic = open(picture, "rb").read()
    kind = 14 if pic[:4] == b"\x89PNG" else 13                     # 13 JPEG, 14 PNG
    top = list(children(data, 0, len(data)))
    moov = [b for b in top if b[0] == b"moov"]
    if not moov or moov[0][1] + moov[0][2] != len(data):
        sys.exit("moov isn't the last box; not changed")
    _, m0, msize, mhead = moov[0]
    hdlr = box(b"hdlr", b"\0\0\0\0" + b"\0\0\0\0" + b"mdir" + b"appl" + b"\0" * 8 + b"\0")
    covr = box(b"covr", box(b"data", struct.pack(">II", kind, 0) + pic))
    meta = box(b"meta", b"\0\0\0\0" + hdlr + box(b"ilst", covr))
    udta = [b for b in children(data, m0 + mhead, m0 + msize) if b[0] == b"udta"]
    if udta and udta[0][1] + udta[0][2] == m0 + msize:              # udta is moov's last child: add meta to it
        _, u0, usize, uhead = udta[0]
        if any(b[0] == b"meta" for b in children(data, u0 + uhead, u0 + usize)):
            sys.exit("there's already a meta box; not changed")
        struct.pack_into(">I", data, u0, usize + len(meta))
    else:
        meta = box(b"udta", meta)
    struct.pack_into(">I", data, m0, msize + len(meta))
    data += meta
    open(mp4, "wb").write(data)
    print(f"{mp4}: cover picture added ({len(pic) // 1024} KB)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
