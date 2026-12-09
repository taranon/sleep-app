"""Draws the app icon (crescent moon + stars on night blue) as PNGs, no extra libraries."""
import struct, zlib, math, random

def png(path, size):
    random.seed(7)
    stars = [(random.random(), random.random(), random.uniform(0.004, 0.009)) for _ in range(14)]
    rows = []
    cx, cy, r = 0.52, 0.48, 0.27          # moon
    ox, oy = cx + 0.12, cy - 0.08         # cut-out circle
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            u, v = (x + .5) / size, (y + .5) / size
            t = v
            col = [int(26 * (1 - t) + 11 * t), int(31 * (1 - t) + 16 * t), int(69 * (1 - t) + 38 * t)]
            d1 = math.hypot(u - cx, v - cy); d2 = math.hypot(u - ox, v - oy)
            aa = 1.5 / size
            a = max(0, min(1, (r - d1) / aa + .5)) * max(0, min(1, (d2 - r * 0.9) / aa + .5))
            # soft glow
            g = max(0, 1 - d1 / (r * 1.8)) ** 2 * 0.25
            col = [c + (255 - c) * g * 0.4 for c in col]
            moon = (255, 213, 154)
            col = [c * (1 - a) + m * a for c, m in zip(col, moon)]
            for sx, sy, sr in stars:
                if math.hypot(u - cx, v - cy) < r * 1.3: continue
                ds = math.hypot(u - sx, v - sy)
                s = max(0, 1 - ds / sr)
                col = [c * (1 - s) + 235 * s for c in col]
            row += bytes(int(max(0, min(255, c))) for c in col)
        rows.append(bytes(row))
    raw = zlib.compress(b"".join(rows), 9)
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)) + chunk(b"IDAT", raw) + chunk(b"IEND", b"")
    open(path, "wb").write(data)

for s in (180, 192, 512):
    png(f"icon-{s}.png", s)
