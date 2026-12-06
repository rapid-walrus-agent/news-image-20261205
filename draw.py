"""Fast 2x-supersampled RGB canvas, SDF shapes, box downsampler, and deterministic PNG writer."""

import math
import struct
import zlib


class Canvas:
    """Flat bytearray RGB canvas with anti-aliased primitives."""

    def __init__(self, width, height, bg=(245, 241, 232)):
        self.w = int(width)
        self.h = int(height)
        r, g, b = bg
        row = bytes((r, g, b)) * self.w
        self.buf = bytearray(row * self.h)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, int(round(x)))
        y0 = max(0, int(round(y)))
        x1 = min(self.w, int(round(x + w)))
        y1 = min(self.h, int(round(y + h)))
        if x0 >= x1 or y0 >= y1:
            return
        cr, cg, cb = color
        span = bytes((cr, cg, cb)) * (x1 - x0)
        stride = self.w * 3
        b0 = x0 * 3
        b1 = x1 * 3
        buf = self.buf
        for yy in range(y0, y1):
            off = yy * stride
            buf[off + b0 : off + b1] = span

    def fill_rect_alpha(self, x, y, w, h, color, alpha):
        if alpha <= 0:
            return
        if alpha >= 1.0:
            self.fill_rect(x, y, w, h, color)
            return
        x0 = max(0, int(round(x)))
        y0 = max(0, int(round(y)))
        x1 = min(self.w, int(round(x + w)))
        y1 = min(self.h, int(round(y + h)))
        if x0 >= x1 or y0 >= y1:
            return
        cr, cg, cb = color
        a = alpha
        ia = 1.0 - a
        stride = self.w * 3
        buf = self.buf
        for yy in range(y0, y1):
            off = yy * stride + x0 * 3
            for _ in range(x0, x1):
                buf[off] = int(buf[off] * ia + cr * a + 0.5)
                buf[off + 1] = int(buf[off + 1] * ia + cg * a + 0.5)
                buf[off + 2] = int(buf[off + 2] * ia + cb * a + 0.5)
                off += 3

    def stroke_rect(self, x, y, w, h, thickness, color):
        t = max(1, int(round(thickness)))
        self.fill_rect(x, y, w, t, color)
        self.fill_rect(x, y + h - t, w, t, color)
        self.fill_rect(x, y, t, h, color)
        self.fill_rect(x + w - t, y, t, h, color)

    def fill_round_rect(self, x, y, w, h, r, color):
        if r <= 0:
            self.fill_rect(x, y, w, h, color)
            return
        r = min(r, w * 0.5, h * 0.5)
        x0 = max(0, int(math.floor(x)))
        y0 = max(0, int(math.floor(y)))
        x1 = min(self.w - 1, int(math.ceil(x + w)))
        y1 = min(self.h - 1, int(math.ceil(y + h)))
        if x0 > x1 or y0 > y1:
            return
        cx_l = x + r
        cx_r = x + w - r
        cy_t = y + r
        cy_b = y + h - r
        cr, cg, cb = color
        buf = self.buf
        stride = self.w * 3
        for yy in range(y0, y1 + 1):
            py = yy + 0.5
            if cy_t <= py <= cy_b:
                ix0 = max(x0, int(math.ceil(x - 0.5)))
                ix1 = min(x1 + 1, int(math.floor(x + w + 0.5)))
                if ix0 < ix1:
                    span = bytes((cr, cg, cb)) * (ix1 - ix0)
                    off = yy * stride
                    buf[off + ix0 * 3 : off + ix1 * 3] = span
                continue
            dy = (cy_t - py) if py < cy_t else (py - cy_b)
            for xx in range(x0, x1 + 1):
                px = xx + 0.5
                if px < cx_l:
                    dx = cx_l - px
                elif px > cx_r:
                    dx = px - cx_r
                else:
                    dx = 0.0
                dist = math.hypot(dx, dy) - r
                if dist <= -0.5:
                    idx = yy * stride + xx * 3
                    buf[idx] = cr
                    buf[idx + 1] = cg
                    buf[idx + 2] = cb
                elif dist < 0.5:
                    a = 0.5 - dist
                    idx = yy * stride + xx * 3
                    ia = 1.0 - a
                    buf[idx] = int(buf[idx] * ia + cr * a + 0.5)
                    buf[idx + 1] = int(buf[idx + 1] * ia + cg * a + 0.5)
                    buf[idx + 2] = int(buf[idx + 2] * ia + cb * a + 0.5)

    def stroke_round_rect(self, x, y, w, h, r, thickness, color):
        r = min(r, w * 0.5, h * 0.5)
        half_t = thickness * 0.5
        x0 = max(0, int(math.floor(x - half_t - 1)))
        y0 = max(0, int(math.floor(y - half_t - 1)))
        x1 = min(self.w - 1, int(math.ceil(x + w + half_t + 1)))
        y1 = min(self.h - 1, int(math.ceil(y + h + half_t + 1)))
        cx_l = x + r
        cx_r = x + w - r
        cy_t = y + r
        cy_b = y + h - r
        cr, cg, cb = color
        buf = self.buf
        stride = self.w * 3
        for yy in range(y0, y1 + 1):
            py = yy + 0.5
            dy_box = max(cy_t - py, 0.0, py - cy_b)
            for xx in range(x0, x1 + 1):
                px = xx + 0.5
                dx_box = max(cx_l - px, 0.0, px - cx_r)
                if dx_box > 0 or dy_box > 0:
                    sdf = math.hypot(dx_box, dy_box) - r
                else:
                    sdf = -min(px - x, x + w - px, py - y, y + h - py)
                dist = abs(sdf) - half_t
                if dist <= -0.5:
                    idx = yy * stride + xx * 3
                    buf[idx] = cr
                    buf[idx + 1] = cg
                    buf[idx + 2] = cb
                elif dist < 0.5:
                    a = 0.5 - dist
                    idx = yy * stride + xx * 3
                    ia = 1.0 - a
                    buf[idx] = int(buf[idx] * ia + cr * a + 0.5)
                    buf[idx + 1] = int(buf[idx + 1] * ia + cg * a + 0.5)
                    buf[idx + 2] = int(buf[idx + 2] * ia + cb * a + 0.5)

    def fill_circle(self, cx, cy, r, color, alpha=1.0):
        if r <= 0 or alpha <= 0:
            return
        x0 = max(0, int(math.floor(cx - r - 1)))
        y0 = max(0, int(math.floor(cy - r - 1)))
        x1 = min(self.w - 1, int(math.ceil(cx + r + 1)))
        y1 = min(self.h - 1, int(math.ceil(cy + r + 1)))
        cr, cg, cb = color
        buf = self.buf
        stride = self.w * 3
        for yy in range(y0, y1 + 1):
            dy = (yy + 0.5) - cy
            for xx in range(x0, x1 + 1):
                dx = (xx + 0.5) - cx
                dist = math.hypot(dx, dy) - r
                if dist <= -0.5:
                    a = alpha
                elif dist < 0.5:
                    a = (0.5 - dist) * alpha
                else:
                    continue
                idx = yy * stride + xx * 3
                if a >= 1.0:
                    buf[idx] = cr
                    buf[idx + 1] = cg
                    buf[idx + 2] = cb
                else:
                    ia = 1.0 - a
                    buf[idx] = int(buf[idx] * ia + cr * a + 0.5)
                    buf[idx + 1] = int(buf[idx + 1] * ia + cg * a + 0.5)
                    buf[idx + 2] = int(buf[idx + 2] * ia + cb * a + 0.5)

    def draw_line(self, x0, y0, x1, y1, thickness, color, alpha=1.0):
        half_t = thickness * 0.5
        min_x = max(0, int(math.floor(min(x0, x1) - half_t - 1)))
        max_x = min(self.w - 1, int(math.ceil(max(x0, x1) + half_t + 1)))
        min_y = max(0, int(math.floor(min(y0, y1) - half_t - 1)))
        max_y = min(self.h - 1, int(math.ceil(max(y0, y1) + half_t + 1)))
        vx = x1 - x0
        vy = y1 - y0
        vlen2 = vx * vx + vy * vy
        cr, cg, cb = color
        buf = self.buf
        stride = self.w * 3
        for yy in range(min_y, max_y + 1):
            py = yy + 0.5
            for xx in range(min_x, max_x + 1):
                px = xx + 0.5
                if vlen2 == 0:
                    d = math.hypot(px - x0, py - y0)
                else:
                    t = ((px - x0) * vx + (py - y0) * vy) / vlen2
                    if t < 0.0:
                        t = 0.0
                    elif t > 1.0:
                        t = 1.0
                    d = math.hypot(px - (x0 + t * vx), py - (y0 + t * vy))
                dist = d - half_t
                if dist <= -0.5:
                    a = alpha
                elif dist < 0.5:
                    a = (0.5 - dist) * alpha
                else:
                    continue
                idx = yy * stride + xx * 3
                if a >= 1.0:
                    buf[idx] = cr
                    buf[idx + 1] = cg
                    buf[idx + 2] = cb
                else:
                    ia = 1.0 - a
                    buf[idx] = int(buf[idx] * ia + cr * a + 0.5)
                    buf[idx + 1] = int(buf[idx + 1] * ia + cg * a + 0.5)
                    buf[idx + 2] = int(buf[idx + 2] * ia + cb * a + 0.5)

    def fill_polygon(self, pts, color, alpha=1.0):
        if len(pts) < 3 or alpha <= 0:
            return
        ys = [p[1] for p in pts]
        y0 = max(0, int(math.floor(min(ys))))
        y1 = min(self.h - 1, int(math.ceil(max(ys))))
        n = len(pts)
        cr, cg, cb = color
        buf = self.buf
        stride = self.w * 3
        for yy in range(y0, y1 + 1):
            py = yy + 0.5
            xs = []
            for i in range(n):
                x1, y_1 = pts[i]
                x2, y_2 = pts[(i + 1) % n]
                if (y_1 <= py < y_2) or (y_2 <= py < y_1):
                    xs.append(x1 + ((py - y_1) / (y_2 - y_1)) * (x2 - x1))
            if not xs:
                continue
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                ix0 = max(0, int(round(xs[k])))
                ix1 = min(self.w, int(round(xs[k + 1])))
                if ix0 >= ix1:
                    continue
                if alpha >= 1.0:
                    span = bytes((cr, cg, cb)) * (ix1 - ix0)
                    off = yy * stride
                    buf[off + ix0 * 3 : off + ix1 * 3] = span
                else:
                    ia = 1.0 - alpha
                    off = yy * stride + ix0 * 3
                    for _ in range(ix0, ix1):
                        buf[off] = int(buf[off] * ia + cr * alpha + 0.5)
                        buf[off + 1] = int(buf[off + 1] * ia + cg * alpha + 0.5)
                        buf[off + 2] = int(buf[off + 2] * ia + cb * alpha + 0.5)
                        off += 3

    def blit_alpha_mask(self, x, y, mw, mh, mask, color):
        ix = int(round(x))
        iy = int(round(y))
        x0 = max(0, -ix)
        y0 = max(0, -iy)
        x1 = min(mw, self.w - ix)
        y1 = min(mh, self.h - iy)
        if x0 >= x1 or y0 >= y1:
            return
        cr, cg, cb = color
        buf = self.buf
        stride = self.w * 3
        for my in range(y0, y1):
            dst_off = (iy + my) * stride + (ix + x0) * 3
            src_off = my * mw + x0
            for _ in range(x0, x1):
                a = mask[src_off]
                src_off += 1
                if a == 255:
                    buf[dst_off] = cr
                    buf[dst_off + 1] = cg
                    buf[dst_off + 2] = cb
                elif a > 0:
                    ia = 255 - a
                    buf[dst_off] = (buf[dst_off] * ia + cr * a + 127) // 255
                    buf[dst_off + 1] = (buf[dst_off + 1] * ia + cg * a + 127) // 255
                    buf[dst_off + 2] = (buf[dst_off + 2] * ia + cb * a + 127) // 255
                dst_off += 3

    def downsample_2x(self):
        out_w = self.w // 2
        out_h = self.h // 2
        out = bytearray(out_w * out_h * 3)
        buf = self.buf
        src_stride = self.w * 3
        dst_stride = out_w * 3
        for y in range(out_h):
            r0 = (y * 2) * src_stride
            r1 = r0 + src_stride
            do = y * dst_stride
            for x in range(out_w):
                s0 = r0 + x * 6
                s1 = r1 + x * 6
                out[do] = (buf[s0] + buf[s0 + 3] + buf[s1] + buf[s1 + 3] + 2) >> 2
                out[do + 1] = (buf[s0 + 1] + buf[s0 + 4] + buf[s1 + 1] + buf[s1 + 4] + 2) >> 2
                out[do + 2] = (buf[s0 + 2] + buf[s0 + 5] + buf[s1 + 2] + buf[s1 + 5] + 2) >> 2
                do += 3
        return out, out_w, out_h


def downsample_to_width(rgb_bytes, src_w, src_h, target_w):
    target_h = max(1, int(round(src_h * (target_w / src_w))))
    out = bytearray(target_w * target_h * 3)
    sx_scale = src_w / target_w
    sy_scale = src_h / target_h
    src_stride = src_w * 3
    for ty in range(target_h):
        sy0 = int(ty * sy_scale)
        sy1 = min(src_h, max(sy0 + 1, int((ty + 1) * sy_scale)))
        for tx in range(target_w):
            sx0 = int(tx * sx_scale)
            sx1 = min(src_w, max(sx0 + 1, int((tx + 1) * sx_scale)))
            sr = sg = sb = cnt = 0
            for sy in range(sy0, sy1):
                off = sy * src_stride + sx0 * 3
                for _ in range(sx0, sx1):
                    sr += rgb_bytes[off]
                    sg += rgb_bytes[off + 1]
                    sb += rgb_bytes[off + 2]
                    off += 3
                    cnt += 1
            do = (ty * target_w + tx) * 3
            out[do] = sr // cnt
            out[do + 1] = sg // cnt
            out[do + 2] = sb // cnt
    return out, target_w, target_h


def _png_chunk(tag, data):
    crc = zlib.crc32(tag + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)


def save_png(rgb_bytes, width, height, path):
    stride = width * 3
    raw = bytearray((stride + 1) * height)
    for y in range(height):
        src = y * stride
        dst = y * (stride + 1)
        raw[dst] = 1
        raw[dst + 1] = rgb_bytes[src]
        raw[dst + 2] = rgb_bytes[src + 1]
        raw[dst + 3] = rgb_bytes[src + 2]
        for i in range(3, stride):
            raw[dst + 1 + i] = (rgb_bytes[src + i] - rgb_bytes[src + i - 3]) & 0xFF
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 9)
    png = b"\x89PNG\r\n\x1a\n" + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", idat) + _png_chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
