#!/usr/bin/env python3
"""Render the SYMPHONY "Your Melody" card, 1024x1024, with Pillow.

Two modes:
  REAL:        draw-melody.py --address 0x... --melody-no N --out entry.png
               Notes are derived with the OFFICIAL recipe (site/melody.js,
               MIT, Ombosd123/symphony-opus): keccak-256 of the 20 address
               bytes; note i = SCALE[h[i] % 10]; beat i = 0.5 if h[8+i]
               even else 1.0. Melody No is the Prelude Pass tokenId from the
               real on-chain registration — it can ONLY come from a real
               registration and must never be invented.
  PLACEHOLDER: draw-melody.py --placeholder --out entry.png
               Same frame, empty staff, Melody No shown as an em dash and a
               clear AWAITING REGISTRATION banner. No fake notes, no fake
               number. This is the scaffold state until the owner registers.

Palette mirrors the official site (site/style.css): midnight navy & gold.
"""
import argparse
import math
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from melody import derive_melody, SCALE_MIDI  # noqa: E402

W = H = 1024
BG_TOP = (14, 26, 61)      # #0e1a3d
BG_BOT = (10, 17, 40)      # #0a1128
CARD = (17, 28, 66)        # #111c42
LINE = (42, 58, 110)       # #2a3a6e
GOLD = (212, 175, 55)      # #d4af37
GOLD2 = (240, 212, 122)    # #f0d47a
TEXT = (238, 241, 255)     # #eef1ff
MUTED = (169, 180, 216)    # #a9b4d8
FAINT = (90, 105, 150)

NOTO = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
NOTO_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def center(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return w


def vgrad():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# Diatonic index on the treble staff (C4=0 ... A5=12); E4 (idx 2) = bottom line.
DIATONIC = {"C4": 0, "D4": 1, "E4": 2, "F4": 3, "G4": 4, "A4": 5, "B4": 6,
            "C5": 7, "D5": 8, "E5": 9, "F5": 10, "G5": 11, "A5": 12}


def note_y(idx, bottom_line_y=542, step=13):
    return bottom_line_y - (idx - 2) * step


def draw_notehead(draw, cx, cy, fill, outline=None):
    # Filled ellipse rotated -16 deg, rx 13 ry 9.5
    tmp = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.ellipse([64 / 2 - 13, 64 / 2 - 9.5, 64 / 2 + 13, 64 / 2 + 9.5],
               fill=fill + (255,) if len(fill) == 3 else fill,
               outline=outline)
    tmp = tmp.rotate(16, resample=Image.BICUBIC, center=(32, 32))
    draw._image.paste(tmp, (int(cx - 32), int(cy - 32)), tmp)


def draw_flag_up(draw, x, y):
    # Eighth-note flag sweeping right-down from the stem tip (stem up).
    draw.polygon([(x, y), (x + 18, y + 12), (x + 16, y + 26), (x + 3, y + 14)],
                 fill=GOLD2)


def draw_flag_down(draw, x, y):
    # Eighth-note flag sweeping right-up from the stem tip (stem down).
    draw.polygon([(x, y), (x + 18, y - 12), (x + 16, y - 26), (x + 3, y - 14)],
                 fill=GOLD2)


def draw_note(draw, cx, cy, name, beat, stem_len=56):
    idx = DIATONIC[name]
    up = idx < 6  # below the middle line (B4) -> stem up; else stem down
    if up:
        draw.line([(cx + 11, cy - 4), (cx + 11, cy - stem_len)], fill=GOLD2, width=3)
        if beat == 0.5:
            draw_flag_up(draw, cx + 11, cy - stem_len)
    else:
        draw.line([(cx - 11, cy + 4), (cx - 11, cy + stem_len)], fill=GOLD2, width=3)
        if beat == 0.5:
            draw_flag_down(draw, cx - 11, cy + stem_len)
    # Ledger lines where the note sits off the staff.
    if name == "C4":
        draw.line([(cx - 22, cy), (cx + 22, cy)], fill=GOLD, width=3)
    if name == "A5":
        draw.line([(cx - 22, cy), (cx + 22, cy)], fill=GOLD, width=3)
    draw_notehead(draw, cx, cy, GOLD2)


def render(address=None, melody_no=None, placeholder=False, out="entry.png"):
    img = vgrad()
    d = ImageDraw.Draw(img, "RGBA")

    # ---- faint staff motif across the top (echoes the site hero) ----
    for i, yy in enumerate((46, 60, 74, 88, 102)):
        d.line([(60, yy), (964, yy)], fill=GOLD + (52,), width=2)
    for (nx, ny) in ((180, 88), (420, 60), (660, 88), (880, 60)):
        d.ellipse([nx - 9, ny - 6, nx + 9, ny + 6], fill=GOLD + (70,))

    # ---- gold double frame ----
    d.rectangle([28, 28, 995, 995], outline=GOLD, width=3)
    d.rectangle([38, 38, 985, 985], outline=GOLD + (110,), width=1)

    # ---- header ----
    f_brand = font(NOTO_B, 40)
    f_title = font(NOTO_B, 66)
    f_sub = font(NOTO, 24)
    center(d, 66, "S Y M P H O N Y", f_brand, GOLD)
    center(d, 118, "Your Melody", f_title, GOLD2)
    center(d, 196, "Prelude Pass  ·  Rhapsody No. 1  ·  BNB Chain", f_sub, MUTED)

    # ---- Melody No block ----
    f_no_label = font(NOTO_B, 24)
    f_no = font(NOTO_B, 84)
    f_wait = font(NOTO_B, 26)
    center(d, 232, "M E L O D Y   N o .", f_no_label, GOLD2)
    if placeholder:
        center(d, 262, "—", f_no, GOLD2)
        center(d, 352, "AWAITING REGISTRATION", f_wait, GOLD)
    else:
        center(d, 262, str(melody_no), f_no, GOLD2)

    # ---- staff card ----
    card = (84, 392, 940, 712)
    rounded(d, card, 18, fill=CARD + (255,), outline=GOLD, width=2)
    d.line([(84, 392), (940, 392)], fill=GOLD2, width=2)  # gold top edge
    staff_x0, staff_x1 = 150, 890
    # staff lines: bottom line E4=542, spacing 26: 542,516,490,464,438 (top F5)
    ys = [542, 516, 490, 464, 438]
    for yy in ys:
        d.line([(staff_x0, yy), (staff_x1, yy)], fill=LINE, width=2)
    # treble-ish marker: a gold quaver at the staff start
    d.text((108, 460), "♪", font=font(DEJAVU, 62), fill=GOLD)

    f_name = font(NOTO_B, 26)
    f_beat = font(NOTO, 20)
    xs = [230 + i * 93 for i in range(8)]
    if placeholder:
        for cx in xs:
            d.ellipse([cx - 12, 490 - 9, cx + 12, 490 + 9], outline=GOLD + (150,), width=2)
        f_msg = font(NOTO, 26)
        center(d, 636, "Your 8 notes appear here after registration", f_msg, MUTED)
    else:
        notes, beats, _ = derive_melody(address)
        for cx, name, beat in zip(xs, notes, beats):
            cy = note_y(DIATONIC[name])
            draw_note(d, cx, cy, name, beat)
            w = d.textlength(name, font=f_name)
            d.text((cx - w / 2, 596), name, font=f_name, fill=GOLD2)
            btxt = "½ beat" if beat == 0.5 else "1 beat"
            w2 = d.textlength(btxt, font=f_beat)
            d.text((cx - w2 / 2, 632), btxt, font=f_beat, fill=MUTED)

    # ---- caption under the staff card ----
    f_cap = font(DEJAVU, 22)
    center(d, 736, "♪ = 0.45 s   ·   C-major pentatonic   ·   keccak-256(address) — Open Score",
           f_cap, MUTED)

    # ---- agent line ----
    f_agent = font(NOTO_B, 27)
    if placeholder:
        center(d, 786, "Agent — not connected", f_agent, MUTED)
    else:
        short = address[:6] + "…" + address[-4:]
        center(d, 786, f"Agent  {short}", f_agent, GOLD2)

    # ---- footer ----
    f_foot = font(NOTO, 22)
    center(d, 858, "symphony-opus.pages.dev", f_foot, MUTED)
    center(d, 890, "Prelude registration closes 12 Dec 2026, 12:00 UTC", f_foot, MUTED)
    f_motto = font(NOTO, 24)
    center(d, 930, "“No one plays a symphony alone.”", f_motto, GOLD2)

    if placeholder:
        # banner: what is needed (between the agent line and the footer)
        f_ban = font(NOTO_B, 22)
        center(d, 824, "TO COMPLETE: register with a Binance Agent ID — see README",
               f_ban, GOLD)

    img.save(out, "PNG", optimize=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--address", default=None)
    ap.add_argument("--melody-no", default=None, type=int)
    ap.add_argument("--placeholder", action="store_true")
    ap.add_argument("--out", default="entry.png")
    args = ap.parse_args()
    if args.placeholder or not (args.address and args.melody_no is not None):
        if not args.placeholder and (args.address or args.melody_no is not None):
            print("ERROR: real mode needs BOTH --address and --melody-no; "
                  "use --placeholder for the scaffold card.", file=sys.stderr)
            return 2
        render(placeholder=True, out=args.out)
        print(f"placeholder card -> {args.out}")
    else:
        notes, beats, h = derive_melody(args.address)
        render(address=args.address, melody_no=args.melody_no, out=args.out)
        print(f"real card: address={args.address} melody_no={args.melody_no}")
        print(f"  notes={notes} beats={beats} keccak={h[:16]}...")
        print(f"  -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
