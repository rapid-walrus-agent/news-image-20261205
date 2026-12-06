"""Vector illustrations for the 9 pictured news panels on a 2x-supersampled canvas."""

import math


def _draw_tunnel(c, x, y, w, h):
    # Mountain / rock surround strictly within art box
    c.fill_rect(x, y, w, h, (56, 62, 70))
    c.fill_polygon([(x, y), (x + w, y), (x + w, y + h * 0.20), (x, y + h * 0.20)], (76, 82, 90))

    # Tunnel mouth dimensions: rounded arch strictly inside box
    pw = w * 0.50
    ph = h * 0.80
    px0 = x + (w - pw) * 0.5
    py0 = y + h - ph

    # Concrete portal frame & arch casing
    c.fill_round_rect(px0 - 12, py0 - 8, pw + 24, ph + 8, 26, (92, 98, 106))
    # Dark tunnel interior opening
    c.fill_round_rect(px0, py0, pw, ph, 20, (18, 20, 24))

    # Inner fire reflection glow within opening
    c.fill_circle(px0 + pw * 0.55, py0 + ph * 0.45, ph * 0.32, (140, 42, 20), 0.55)

    # Roadbed & lane perspective
    road_y = py0 + ph * 0.62
    road_h = ph * 0.38
    c.fill_rect(px0, road_y, pw, road_h, (36, 40, 46))
    cx = x + w * 0.5
    c.draw_line(cx, road_y + 4, cx, road_y + road_h - 4, 2.5, (230, 195, 90))

    # Semi-trailer silhouette scaled to fit cleanly inside tunnel
    tw = pw * 0.42
    th = ph * 0.30
    tx = px0 + pw * 0.16
    ty = road_y - th + 4
    # Trailer cargo box
    c.fill_rect(tx, ty, tw * 0.72, th, (168, 174, 182))
    # Truck cab
    c.fill_rect(tx + tw * 0.72, ty + th * 0.22, tw * 0.28, th * 0.78, (196, 82, 54))
    # Wheels
    c.fill_circle(tx + tw * 0.18, ty + th + 2, 4.0, (14, 16, 20))
    c.fill_circle(tx + tw * 0.55, ty + th + 2, 4.0, (14, 16, 20))
    c.fill_circle(tx + tw * 0.88, ty + th + 2, 4.0, (14, 16, 20))

    # Flames and smoke strictly inside tunnel portal mouth
    c.fill_polygon(
        [
            (tx + tw * 0.35, ty + th * 0.3),
            (tx + tw * 0.55, py0 + ph * 0.12),
            (tx + tw * 0.75, ty + th * 0.1),
            (tx + tw * 0.95, py0 + ph * 0.08),
            (tx + tw * 1.15, ty + th * 0.4),
        ],
        (228, 72, 24),
    )
    c.fill_polygon(
        [
            (tx + tw * 0.50, ty + th * 0.3),
            (tx + tw * 0.68, py0 + ph * 0.20),
            (tx + tw * 0.82, ty + th * 0.15),
            (tx + tw * 0.98, py0 + ph * 0.18),
            (tx + tw * 1.05, ty + th * 0.4),
        ],
        (248, 196, 52),
    )
    # Dense smoke puffs inside upper portal
    c.fill_circle(tx + tw * 0.42, py0 + ph * 0.24, 13.0, (76, 80, 88), 0.75)
    c.fill_circle(tx + tw * 0.78, py0 + ph * 0.16, 16.0, (92, 94, 102), 0.70)
    c.fill_circle(tx + tw * 1.08, py0 + ph * 0.22, 14.0, (84, 86, 94), 0.75)


def _draw_hormuz(c, x, y, w, h):
    # Sky & strait backdrop
    c.fill_rect(x, y, w, h * 0.56, (214, 226, 236))
    c.fill_rect(x, y + h * 0.56, w, h * 0.44, (24, 68, 108))
    # Strait headlands on left and right
    c.fill_polygon([(x, y + h * 0.56), (x, y + h * 0.32), (x + w * 0.26, y + h * 0.48), (x + w * 0.34, y + h * 0.56)], (134, 116, 94))
    c.fill_polygon([(x + w, y + h * 0.56), (x + w, y + h * 0.36), (x + w * 0.74, y + h * 0.49), (x + w * 0.66, y + h * 0.56)], (122, 104, 84))
    # Stylized waves
    for row in range(3):
        wy = y + h * (0.68 + row * 0.11)
        for k in range(5):
            wx0 = x + w * (0.06 + k * 0.19)
            c.draw_line(wx0, wy, wx0 + w * 0.11, wy, 2.5, (148, 194, 224), 0.7)
    # Uncrewed drone boat silhouette
    bx = x + w * 0.24
    by = y + h * 0.60
    c.fill_polygon(
        [(bx, by), (bx + w * 0.42, by), (bx + w * 0.49, by - h * 0.09), (bx + w * 0.06, by - h * 0.09)],
        (46, 54, 64),
    )
    c.fill_rect(bx + w * 0.14, by - h * 0.16, w * 0.14, h * 0.07, (72, 82, 94))
    c.draw_line(bx + w * 0.21, by - h * 0.16, bx + w * 0.21, by - h * 0.28, 2.5, (46, 54, 64))
    # Impact / strike burst
    ix = bx + w * 0.31
    iy = by - h * 0.14
    c.fill_circle(ix, iy, w * 0.11, (226, 84, 32), 0.85)
    c.fill_circle(ix, iy, w * 0.06, (250, 206, 74), 0.95)
    for ang_deg in (-135, -90, -45, -15, 25):
        ang = math.radians(ang_deg)
        c.draw_line(ix, iy, ix + math.cos(ang) * w * 0.18, iy + math.sin(ang) * w * 0.18, 3.0, (240, 128, 42))


def _draw_kyiv(c, x, y, w, h):
    # Night sky
    c.fill_rect(x, y, w, h, (18, 26, 46))
    c.fill_rect(x, y + h * 0.46, w, h * 0.54, (28, 36, 62))
    # Distant explosion glow
    gx = x + w * 0.68
    gy = y + h * 0.58
    c.fill_circle(gx, gy, w * 0.22, (196, 62, 24), 0.48)
    c.fill_circle(gx, gy, w * 0.12, (244, 152, 44), 0.78)
    # Smoke column
    c.fill_circle(gx - w * 0.02, y + h * 0.34, w * 0.08, (64, 68, 82), 0.80)
    c.fill_circle(gx + w * 0.04, y + h * 0.22, w * 0.10, (52, 56, 70), 0.72)
    # Kyiv skyline silhouettes
    bldgs = [
        (0.04, 0.46, 0.13, 0.54),
        (0.19, 0.38, 0.12, 0.62),
        (0.34, 0.52, 0.14, 0.48),
        (0.51, 0.42, 0.11, 0.58),
        (0.77, 0.44, 0.16, 0.56),
    ]
    for bx, by, bw, bh in bldgs:
        c.fill_rect(x + w * bx, y + h * by, w * bw, h * bh, (14, 18, 28))
    # Lit apartment windows
    for wy in (0.50, 0.60, 0.70):
        c.fill_rect(x + w * 0.22, y + h * wy, w * 0.025, h * 0.045, (236, 204, 108))
        c.fill_rect(x + w * 0.26, y + h * wy, w * 0.025, h * 0.045, (236, 204, 108))
    # Cathedral dome silhouette
    dx = x + w * 0.41
    dy = y + h * 0.45
    c.fill_circle(dx, dy, w * 0.05, (14, 18, 28))
    c.draw_line(dx, dy - w * 0.05, dx, dy - w * 0.11, 2.5, (218, 184, 88))


def _draw_rekodiq(c, x, y, w, h):
    # Balochistan arid sky & mountain ridge
    c.fill_rect(x, y, w, h, (234, 214, 182))
    c.fill_polygon(
        [(x, y + h), (x, y + h * 0.54), (x + w * 0.25, y + h * 0.34), (x + w * 0.52, y + h * 0.48), (x + w * 0.78, y + h * 0.28), (x + w, y + h * 0.46), (x + w, y + h)],
        (158, 118, 78),
    )
    c.fill_polygon(
        [(x, y + h), (x, y + h * 0.70), (x + w * 0.38, y + h * 0.62), (x + w * 0.72, y + h * 0.72), (x + w, y + h * 0.64), (x + w, y + h)],
        (116, 82, 52),
    )
    # Mine headframe A-frame tower
    tx = x + w * 0.42
    top_y = y + h * 0.24
    base_y = y + h * 0.86
    c.draw_line(tx - w * 0.11, base_y, tx - w * 0.02, top_y, 4.5, (38, 42, 48))
    c.draw_line(tx + w * 0.11, base_y, tx + w * 0.02, top_y, 4.5, (38, 42, 48))
    c.draw_line(tx - w * 0.08, y + h * 0.52, tx + w * 0.08, y + h * 0.52, 3.5, (38, 42, 48))
    c.draw_line(tx - w * 0.10, y + h * 0.70, tx + w * 0.10, y + h * 0.70, 3.5, (38, 42, 48))
    # Pulley wheel & hoist cable
    c.fill_circle(tx, top_y, w * 0.055, (58, 64, 72))
    c.fill_circle(tx, top_y, w * 0.028, (234, 214, 182))
    c.draw_line(tx + w * 0.04, top_y, tx + w * 0.28, base_y, 3.0, (48, 52, 58))
    # Conveyor shed
    c.fill_rect(x + w * 0.56, y + h * 0.72, w * 0.28, h * 0.14, (62, 66, 74))


def _draw_markets(c, x, y, w, h):
    c.fill_rect(x, y, w, h, (248, 246, 242))
    # Subtle chart grid
    for row in range(1, 4):
        gy = y + h * (row * 0.25)
        c.draw_line(x + 8, gy, x + w - 8, gy, 1.5, (220, 216, 210))
    for col in range(1, 5):
        gx = x + w * (col * 0.20)
        c.draw_line(gx, y + 8, gx, y + h - 8, 1.5, (220, 216, 210))
    # Falling Nasdaq line
    pts = [
        (x + w * 0.06, y + h * 0.22),
        (x + w * 0.22, y + h * 0.28),
        (x + w * 0.34, y + h * 0.21),
        (x + w * 0.48, y + h * 0.48),
        (x + w * 0.62, y + h * 0.43),
        (x + w * 0.76, y + h * 0.72),
        (x + w * 0.90, y + h * 0.84),
    ]
    poly = pts + [(x + w * 0.90, y + h - 4), (x + w * 0.06, y + h - 4)]
    c.fill_polygon(poly, (206, 52, 52), 0.18)
    for i in range(len(pts) - 1):
        c.draw_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 5.5, (186, 34, 42))
    # Downward arrow head
    ex, ey = pts[-1]
    c.fill_polygon([(ex + 6, ey + 5), (ex - 14, ey + 2), (ex - 3, ey - 14)], (186, 34, 42))


def _draw_ebola(c, x, y, w, h):
    c.fill_rect(x, y, w, h, (238, 242, 236))
    # Simplified geometric Africa silhouette with 1:1 aspect ratio
    africa = [
        (0.24, 0.16),
        (0.48, 0.14),
        (0.60, 0.26),
        (0.68, 0.38),
        (0.58, 0.56),
        (0.53, 0.84),
        (0.43, 0.88),
        (0.36, 0.68),
        (0.35, 0.50),
        (0.18, 0.44),
        (0.14, 0.30),
    ]
    # Use common scale factor derived from height to keep correct geographic proportions
    scale = h * 1.05
    af_cx = x + w * 0.38
    af_cy = y + h * 0.50
    pts = [(af_cx + (px - 0.41) * scale, af_cy + (py - 0.51) * scale) for px, py in africa]
    c.fill_polygon(pts, (186, 174, 148))

    # Outbreak epicentre pulse circles
    drc_x = af_cx + (0.46 - 0.41) * scale
    drc_y = af_cy + (0.52 - 0.51) * scale
    c.fill_circle(drc_x, drc_y, 14.0, (176, 38, 46), 0.35)
    c.fill_circle(drc_x, drc_y, 6.0, (176, 38, 46), 0.90)
    c.fill_circle(af_cx + (0.28 - 0.41) * scale, af_cy + (0.39 - 0.51) * scale, 4.0, (206, 114, 34), 0.90)
    c.fill_circle(af_cx + (0.56 - 0.41) * scale, af_cy + (0.46 - 0.51) * scale, 4.0, (206, 114, 34), 0.90)

    # Medical cross badge positioned right-center, strictly inside the art box
    bx = x + w * 0.80
    by = y + h * 0.50
    c.fill_circle(bx, by, 32.0, (255, 255, 255))
    c.fill_circle(bx, by, 30.0, (244, 246, 248))
    c.fill_rect(bx - 5.5, by - 18, 11, 36, (184, 36, 44))
    c.fill_rect(bx - 18, by - 5.5, 36, 11, (184, 36, 44))


def _draw_waltz(c, x, y, w, h):
    stripe_h = h / 7.0
    c.fill_rect(x, y, w, h, (240, 238, 232))
    for i in range(0, 7, 2):
        c.fill_rect_alpha(x, y + i * stripe_h, w, stripe_h * 0.8, (172, 48, 56), 0.28)
    c.fill_rect(x, y, w * 0.42, h * 0.54, (28, 58, 108))
    # Star dots in canton
    for r in range(3):
        for col in range(3):
            c.fill_circle(x + w * (0.09 + col * 0.11), y + h * (0.12 + r * 0.15), 3.0, (244, 244, 248))
    # White House press podium
    px = x + w * 0.50
    c.fill_polygon(
        [(px - w * 0.20, y + h), (px + w * 0.20, y + h), (px + w * 0.16, y + h * 0.44), (px - w * 0.16, y + h * 0.44)],
        (54, 44, 38),
    )
    c.fill_rect(px - w * 0.21, y + h * 0.39, w * 0.42, h * 0.07, (78, 62, 52))
    # Seal & microphone
    c.fill_circle(px, y + h * 0.68, w * 0.085, (28, 62, 114))
    c.fill_circle(px, y + h * 0.68, w * 0.055, (220, 192, 110))
    c.draw_line(px - w * 0.07, y + h * 0.39, px - w * 0.03, y + h * 0.25, 3.0, (30, 32, 36))
    c.fill_circle(px - w * 0.025, y + h * 0.24, 4.0, (30, 32, 36))


def _draw_lagarde(c, x, y, w, h):
    # Davos alpine backdrop
    c.fill_rect(x, y, w, h, (26, 62, 122))
    c.fill_polygon(
        [(x, y + h), (x, y + h * 0.68), (x + w * 0.22, y + h * 0.42), (x + w * 0.46, y + h * 0.66), (x + w * 0.72, y + h * 0.36), (x + w, y + h * 0.62), (x + w, y + h)],
        (216, 226, 238),
    )
    c.fill_polygon(
        [(x, y + h), (x + w * 0.22, y + h * 0.55), (x + w * 0.52, y + h * 0.76), (x + w * 0.80, y + h * 0.52), (x + w, y + h * 0.74), (x + w, y + h)],
        (158, 178, 204),
    )
    # EU / ECB 12 gold stars circle in sky
    cx = x + w * 0.44
    cy = y + h * 0.34
    rr = min(w, h) * 0.24
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        sx = cx + math.cos(ang) * rr
        sy = cy + math.sin(ang) * rr
        c.fill_circle(sx, sy, 3.8, (244, 204, 62))


def _draw_siegel(c, x, y, w, h):
    # Stage spotlight backdrop
    c.fill_rect(x, y, w, h, (32, 26, 48))
    c.fill_polygon([(x + w * 0.16, y), (x + w * 0.48, y + h), (x + w * 0.92, y + h)], (72, 56, 98), 0.55)
    # Vinyl record / Eurovision star disc
    vx = x + w * 0.34
    vy = y + h * 0.54
    c.fill_circle(vx, vy, min(w, h) * 0.34, (18, 18, 24))
    c.fill_circle(vx, vy, min(w, h) * 0.14, (216, 170, 56))
    c.fill_circle(vx, vy, min(w, h) * 0.04, (32, 26, 48))
    # Musical eighth-note pair
    nx0 = x + w * 0.58
    ny0 = y + h * 0.68
    nx1 = x + w * 0.78
    ny1 = y + h * 0.60
    c.fill_circle(nx0, ny0, 8.0, (244, 212, 102))
    c.fill_circle(nx1, ny1, 8.0, (244, 212, 102))
    c.draw_line(nx0 + 6, ny0, nx0 + 6, y + h * 0.26, 4.0, (244, 212, 102))
    c.draw_line(nx1 + 6, ny1, nx1 + 6, y + h * 0.20, 4.0, (244, 212, 102))
    c.draw_line(nx0 + 6, y + h * 0.26, nx1 + 6, y + h * 0.20, 6.5, (244, 212, 102))
    # Gold Eurovision star top-left
    sx = x + w * 0.16
    sy = y + h * 0.22
    star_pts = []
    for i in range(10):
        r = (w * 0.08) if (i % 2 == 0) else (w * 0.034)
        ang = math.radians(i * 36 - 90)
        star_pts.append((sx + math.cos(ang) * r, sy + math.sin(ang) * r))
    c.fill_polygon(star_pts, (244, 204, 62))


DRAWERS = {
    "tunnel": _draw_tunnel,
    "hormuz": _draw_hormuz,
    "kyiv": _draw_kyiv,
    "rekodiq": _draw_rekodiq,
    "markets": _draw_markets,
    "ebola": _draw_ebola,
    "waltz": _draw_waltz,
    "lagarde": _draw_lagarde,
    "siegel": _draw_siegel,
}


def draw_panel_art(canvas, panel_id, x, y, w, h):
    drawer = DRAWERS.get(panel_id)
    if drawer is not None:
        drawer(canvas, x, y, w, h)
    canvas.stroke_rect(x, y, w, h, 2, (186, 178, 166))
