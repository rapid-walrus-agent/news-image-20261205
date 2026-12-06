"""Entry point for 'THE WORLD IN ONE DAY' broadsheet generator."""

import os
import sys

# Ensure sibling modules can be imported when run from any working directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import content
import draw
import font
import panels

# Canvas dimensions for 2x supersampling
W2 = 2048
H2 = 2048

# Palette
C_BG = (246, 243, 237)
C_INK = (20, 24, 30)
C_MUTED = (94, 98, 106)
C_BORDER = (198, 192, 182)
C_BORDER_DARK = (46, 52, 62)
C_NAVY = (22, 34, 52)
C_WHITE = (255, 255, 255)
C_GOLD = (204, 154, 48)
C_ACCENT_RED = (182, 42, 42)
C_PANEL_BG = (252, 250, 246)


def _draw_chip(c, x, y, certainty_key, px_size=18):
    meta = content.CERTAINTY_META.get(certainty_key, content.CERTAINTY_META["REPORTED"])
    label = meta["label"]
    tw = font.measure_text(label, px_size, bold=True, tracking=0.8)
    pad_x = 10
    pad_y = 5
    chip_w = tw + pad_x * 2
    chip_h = px_size + pad_y * 2
    c.fill_round_rect(x, y, chip_w, chip_h, 4, meta["bg"])
    font.draw_text(c, x + pad_x, y + pad_y + 1, label, px_size, meta["fg"], bold=True, tracking=0.8)
    return chip_w, chip_h


def _draw_masthead(c):
    # Outer frame border
    c.stroke_rect(24, 24, W2 - 48, H2 - 48, 3, C_BORDER_DARK)
    c.stroke_rect(28, 28, W2 - 56, H2 - 56, 1, C_BORDER)

    # Masthead top kicker
    font.draw_text(c, 44, 42, content.MASTHEAD["kicker"], 20, C_MUTED, bold=True, tracking=2.2)
    font.draw_text(c, W2 - 44, 42, content.MASTHEAD["sub"], 20, C_MUTED, bold=True, tracking=1.2, align="right")
    c.draw_line(44, 70, W2 - 44, 70, 2, C_BORDER)

    # Main Title
    title_str = content.MASTHEAD["title"]
    font.draw_text(c, 44, 82, title_str, 78, C_INK, bold=True, tracking=1.5)

    # Large Masthead Date display
    date_str = content.MASTHEAD["date"]
    font.draw_text(c, W2 - 44, 94, date_str, 42, C_INK, bold=True, tracking=1.8, align="right")
    font.draw_text(c, W2 - 44, 144, "SPECIAL REVISED EDITION · BROADSHEET DISPATCH", 19, C_ACCENT_RED, bold=True, tracking=1.0, align="right")

    c.draw_line(44, 172, W2 - 44, 172, 4, C_INK)
    c.draw_line(44, 178, W2 - 44, 178, 1, C_BORDER)

    # Saturday in Numbers strip banner
    strip_y = 186
    strip_h = 52
    c.fill_rect(44, strip_y, W2 - 88, strip_h, C_NAVY)

    tag_w = font.measure_text("SATURDAY IN NUMBERS", 20, bold=True, tracking=1.5) + 24
    c.fill_rect(44, strip_y, tag_w, strip_h, C_GOLD)
    font.draw_text(c, 56, strip_y + 15, "SATURDAY IN NUMBERS", 20, C_INK, bold=True, tracking=1.5)

    # Number items joined by middle dot
    items_str = "   ·   ".join(content.NUMBERS_STRIP)
    font.draw_text(c, 44 + tag_w + 24, strip_y + 15, items_str, 21, C_WHITE, bold=True, tracking=0.8)


def _draw_pictured_panels(c):
    start_y = 252
    grid_cols = 3
    grid_rows = 3
    col_w = (W2 - 88 - (grid_cols - 1) * 20) // grid_cols
    row_h = 368

    for idx, p in enumerate(content.PANELS):
        col = idx % grid_cols
        row = idx // grid_cols
        px = 44 + col * (col_w + 20)
        py = start_y + row * (row_h + 16)

        # Panel background card
        c.fill_rect(px, py, col_w, row_h, C_PANEL_BG)
        c.stroke_rect(px, py, col_w, row_h, 2, C_BORDER)

        # Top header inside panel: Tag and Certainty Chip
        tag_y = py + 12
        font.draw_text(c, px + 12, tag_y + 4, p["tag"], 19, C_NAVY, bold=True, tracking=1.2)
        _draw_chip(c, px + col_w - 110, tag_y, p["certainty"], px_size=16)

        # Artwork box
        art_x = px + 12
        art_y = py + 40
        art_w = col_w - 24
        art_h = 148
        panels.draw_panel_art(c, p["id"], art_x, art_y, art_w, art_h)

        # Headline (boosted to 30px for high-contrast legibility even at 300px preview scale)
        hl_y = art_y + art_h + 9
        font.draw_text(c, px + 12, hl_y, p["headline"], 30, C_INK, bold=True, tracking=0.3)

        # Body text (wrapped, 24px high font giving crisp 12-13px at 1024)
        body_y = hl_y + 38
        lines = font.wrap_text(p["body"], col_w - 24, 24, bold=False)
        cur_by = body_y
        for ln in lines[:3]:
            font.draw_text(c, px + 12, cur_by, ln, 24, C_INK, bold=False)
            cur_by += 28

        # Source tag
        src_str = "Source: " + p["source"]
        font.draw_text(c, px + 12, py + row_h - 24, src_str, 18, C_MUTED, bold=False, tracking=0.4)


def _draw_also_on_saturday_and_extras(c):
    section_y = 1420
    c.draw_line(44, section_y, W2 - 44, section_y, 4, C_INK)
    c.draw_line(44, section_y + 6, W2 - 44, section_y + 6, 1, C_BORDER)

    # Section banner title
    banner_y = section_y + 14
    font.draw_text(c, 44, banner_y, "ALSO ON SATURDAY", 32, C_INK, bold=True, tracking=1.5)
    font.draw_text(c, 375, banner_y + 7, "·   WORLD DISPATCHES & DEVELOPMENTS ACROSS 5 DEC 2026", 21, C_MUTED, bold=True, tracking=0.8)

    # 3-column bottom layout:
    # Col 1: 8 stories
    # Col 2: 8 stories
    # Col 3: Date Check box + Certainty Legend box
    col_w = (W2 - 88 - 40) // 3
    c1_x = 44
    c2_x = 44 + col_w + 20
    c3_x = 44 + (col_w + 20) * 2

    stories = content.ALSO_ON_SATURDAY
    # Draw Column 1 and Column 2 stories
    for idx, item in enumerate(stories):
        if idx < 8:
            sx = c1_x
            sy = banner_y + 44 + idx * 64
        elif idx < 16:
            sx = c2_x
            sy = banner_y + 44 + (idx - 8) * 64
        else:
            break

        # Story row separator
        c.draw_line(sx, sy + 58, sx + col_w, sy + 58, 1, C_BORDER)

        # Region tag + Certainty chip
        cw, _ = _draw_chip(c, sx, sy, item["certainty"], px_size=15)
        reg_text = item["region"] + " · "
        font.draw_text(c, sx + cw + 10, sy + 2, reg_text, 19, C_NAVY, bold=True, tracking=0.8)
        reg_w = font.measure_text(reg_text, 19, bold=True, tracking=0.8)

        # Headline snippet
        avail_w = col_w - (cw + 12 + reg_w)
        hl_lines = font.wrap_text(item["headline"], avail_w, 23, bold=True)
        first_hl = hl_lines[0] if hl_lines else item["headline"]
        font.draw_text(c, sx + cw + 10 + reg_w, sy + 1, first_hl, 23, C_INK, bold=True)

        # Second line: remaining headline or details + source
        second_line = ""
        if len(hl_lines) > 1:
            second_line = hl_lines[1] + "  —  "
        second_line += "Source: " + item["source"]
        font.draw_text(c, sx + 4, sy + 30, second_line, 19, C_MUTED, bold=False, tracking=0.3)

    # Column 3: DATE CHECK BOX & CERTAINTY LEGEND BOX
    # 1. Date Check Box
    dc_y = banner_y + 44
    dc_h = 246
    c.fill_rect(c3_x, dc_y, col_w, dc_h, (254, 248, 246))
    c.stroke_rect(c3_x, dc_y, col_w, dc_h, 2, C_ACCENT_RED)

    # Header tab for Date Check
    c.fill_rect(c3_x, dc_y, col_w, 36, C_ACCENT_RED)
    font.draw_text(c, c3_x + 12, dc_y + 8, "DATE CHECK — LEFT OUT AS OTHER DAYS' NEWS", 18, C_WHITE, bold=True, tracking=1.0)

    for i, left_item in enumerate(content.LEFT_OUT):
        item_y = dc_y + 48 + i * 46
        # Bullet marker
        c.fill_circle(c3_x + 18, item_y + 11, 4, C_ACCENT_RED)
        lines = font.wrap_text(left_item, col_w - 36, 21, bold=False)
        cur_iy = item_y
        for ln in lines[:2]:
            font.draw_text(c, c3_x + 30, cur_iy, ln, 21, C_INK, bold=False)
            cur_iy += 22

    # 2. Certainty Legend Box
    lg_y = dc_y + dc_h + 14
    lg_h = 250
    c.fill_rect(c3_x, lg_y, col_w, lg_h, C_PANEL_BG)
    c.stroke_rect(c3_x, lg_y, col_w, lg_h, 2, C_NAVY)

    c.fill_rect(c3_x, lg_y, col_w, 36, C_NAVY)
    font.draw_text(c, c3_x + 12, lg_y + 8, "VERIFICATION STANDARDS & CERTAINTY LEGEND", 18, C_WHITE, bold=True, tracking=1.0)

    keys = ["OFFICIAL", "CONFIRMED", "REPORTED", "CLAIM"]
    for i, k in enumerate(keys):
        ky = lg_y + 46 + i * 48
        _draw_chip(c, c3_x + 14, ky, k, px_size=16)
        desc = content.CERTAINTY_META[k]["desc"]
        font.draw_text(c, c3_x + 142, ky + 4, desc, 21, C_INK, bold=False, tracking=0.5)
        if i < len(keys) - 1:
            c.draw_line(c3_x + 14, ky + 40, c3_x + col_w - 14, ky + 40, 1, C_BORDER)


def render_page():
    print("Initializing 2048x2048 canvas for 2x supersampling...")
    c = draw.Canvas(W2, H2, bg=C_BG)

    print("Drawing masthead and date...")
    _draw_masthead(c)

    print("Drawing 9 pictured news panels...")
    _draw_pictured_panels(c)

    print("Drawing 'ALSO ON SATURDAY', Date Check, and Certainty Legend...")
    _draw_also_on_saturday_and_extras(c)

    print("Downsampling 2x via box averaging to 1024x1024...")
    rgb_1024, out_w, out_h = c.downsample_2x()
    return rgb_1024, out_w, out_h


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.join(SCRIPT_DIR, "out"))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    rgb_1024, out_w, out_h = render_page()

    print(f"Saving final deterministic PNG to {out_path}...")
    draw.save_png(rgb_1024, out_w, out_h, out_path)

    file_size = os.path.getsize(out_path)
    print(f"Render complete: {out_w}x{out_h}, {file_size} bytes ({file_size / (1024 * 1024):.3f} MiB)")

    # Generate 300px downscale to perform legibility check
    preview_300_path = os.path.join(out_dir, "preview_300px.png")
    rgb_300, w_300, h_300 = draw.downsample_to_width(rgb_1024, out_w, out_h, 300)
    draw.save_png(rgb_300, w_300, h_300, preview_300_path)
    print(f"300px legibility preview saved to {preview_300_path} ({w_300}x{h_300})")


if __name__ == "__main__":
    main()
