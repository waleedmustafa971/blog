"""Draws the SVG illustrations for the computer vision article.

Run:  python scripts/illustrations.py
Output goes to src/assets/illustrations/. Colours come from CSS classes in
src/styles/global.css (.ink, .acc, .soft ...) so the drawings follow the
light and dark themes. Only the "photo" parts use fixed colours.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "src" / "assets" / "illustrations"
OUT.mkdir(parents=True, exist_ok=True)


def svg(w, h, body, defs=""):
    d = f"<defs>{defs}</defs>" if defs else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">{d}{body}</svg>\n')


def t(x, y, s, cls="", anchor="start", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{c}{extra}>{escape(str(s))}</text>'


def rect(x, y, w, h, cls="", rx=0, extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}"{c}{extra}/>'


def line(x1, y1, x2, y2, cls="ink", extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"{extra}/>'


def arrow(x1, y1, x2, y2, cls="mut-s"):
    """Straight arrow with an open head at (x2, y2)."""
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    L = 8
    p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
    p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
    return (line(x1, y1, x2, y2, cls) +
            f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {x2:.1f},{y2:.1f} {p2[0]:.1f},{p2[1]:.1f}" '
            f'class="{cls}" stroke-linecap="round" stroke-linejoin="round"/>')


def gray(v):
    return f"rgb({v},{v},{v})"


def car_front(x, y, s=1.0, plate="A 12345"):
    """A simple front view of a car, drawn in a 200 x 140 box."""
    g = [f'<g transform="translate({x},{y}) scale({s})">']
    g.append('<polygon points="48,18 152,18 174,68 26,68" class="soft"/>')
    g.append('<polygon points="48,18 152,18 174,68 26,68" class="ink" stroke-linejoin="round"/>')
    g.append('<polygon points="58,28 142,28 158,62 42,62" class="paper"/>')
    g.append('<polygon points="58,28 142,28 158,62 42,62" class="mut-s"/>')
    g.append(rect(8, 64, 184, 56, "paper", 14))
    g.append(rect(8, 64, 184, 56, "ink", 14))
    g.append('<ellipse cx="36" cy="84" rx="15" ry="8" class="ink"/>')
    g.append('<ellipse cx="164" cy="84" rx="15" ry="8" class="ink"/>')
    g.append(rect(70, 76, 60, 12, "mut-s", 3))
    g.append(rect(68, 95, 64, 19, "paper", 2))
    g.append(rect(68, 95, 64, 19, "ink", 2))
    g.append(t(100, 109, plate, "mono t-s bold", "middle"))
    g.append(rect(20, 118, 28, 18, "ink-f", 4))
    g.append(rect(152, 118, 28, 18, "ink-f", 4))
    g.append(rect(0, 50, 14, 9, "ink", 3))
    g.append(rect(186, 50, 14, 9, "ink", 3))
    g.append("</g>")
    return "".join(g)


def save(name, content):
    (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print("wrote", name)


# 1. A photo is a grid of numbers ------------------------------------------

SEVEN = [
    [235, 235, 235, 235, 235, 235, 235],
    [235, 30, 25, 25, 28, 40, 235],
    [235, 235, 235, 230, 180, 35, 235],
    [235, 235, 235, 210, 40, 150, 235],
    [235, 235, 230, 90, 60, 230, 235],
    [235, 235, 200, 35, 170, 235, 235],
    [235, 235, 120, 50, 235, 235, 235],
    [235, 235, 30, 190, 235, 235, 235],
    [235, 235, 235, 235, 235, 235, 235],
]


def fig_pixels():
    W, H = 720, 350
    b = []
    cs = 28
    ox, oy = 50, 40
    b.append(f'<g class="photo">')
    for r, row in enumerate(SEVEN):
        for c, v in enumerate(row):
            b.append(rect(ox + c * cs, oy + r * cs, cs, cs, extra=f' fill="{gray(v)}"'))
    b.append("</g>")
    b.append(rect(ox, oy, cs * 7, cs * 9, "faint-s"))
    b.append(t(ox + cs * 3.5, oy + cs * 9 + 30, "What you see", "t-l", "middle"))
    b.append(t(ox + cs * 3.5, oy + cs * 9 + 50, "a tiny, zoomed-in photo of a 7", "t-mut", "middle"))

    b.append(arrow(275, 166, 345, 166))

    cw, ch = 44, 28
    rx = 370
    for r, row in enumerate(SEVEN):
        for c, v in enumerate(row):
            x, y = rx + c * cw, oy + r * ch
            if v < 200:
                b.append(rect(x, y, cw, ch, "soft"))
            b.append(rect(x, y, cw, ch, "rule-s"))
            cls = "mono t-s" + (" t-acc bold" if v < 200 else " t-faint")
            b.append(t(x + cw / 2, y + 18.5, v, cls, "middle"))
    b.append(rect(rx, oy, cw * 7, ch * 9, "faint-s"))
    b.append(t(rx + cw * 3.5, oy + ch * 9 + 30, "What the computer gets", "t-l", "middle"))
    b.append(t(rx + cw * 3.5, oy + ch * 9 + 50, "0 is black, 255 is white", "t-mut", "middle"))
    save("pixels", svg(W, H, "".join(b)))


# 2. Colour is three numbers -------------------------------------------------

def fig_rgb():
    W, H = 720, 250
    b = []
    b.append(t(40, 36, "One pixel from a red car", "t-l"))
    b.append(rect(40, 56, 120, 120, extra=' fill="rgb(200,30,40)" class="photo" rx="6"'))
    b.append(t(100, 200, "what you see", "t-mut", "middle"))
    b.append(t(196, 124, "=", "t-xl", "middle"))
    rows = [("Red", 200, "rgb(200,40,48)"), ("Green", 30, "rgb(40,150,70)"), ("Blue", 40, "rgb(45,90,200)")]
    bx, bw = 300, 300
    for i, (name, v, col) in enumerate(rows):
        y = 62 + i * 40
        b.append(t(bx - 14, y + 15, name, "", "end"))
        b.append(rect(bx, y, bw, 22, "rule-s", 3))
        b.append(rect(bx, y, bw * v / 255, 22, extra=f' fill="{col}" rx="3" class="photo"'))
        b.append(t(bx + bw + 14, y + 16, v, "mono bold"))
    b.append(t(bx - 14, 200, "how bright each colour is, from 0 to 255", "t-mut"))
    b.append(t(40, 236, "A Full HD camera frame: 1920 × 1080 pixels × 3 numbers = 6,220,800 numbers, about 30 times a second.", "t-mut"))
    save("rgb", svg(W, H, "".join(b)))


# 3. Convolution: multiply and add -------------------------------------------

def fig_convolution():
    W, H = 720, 290
    b = []
    cs = 38
    ox, oy = 30, 52
    patch = [[10, 10, 200, 200, 200] for _ in range(5)]
    b.append(t(ox, 32, "Image patch", "t-l"))
    for r in range(5):
        for c in range(5):
            v = patch[r][c]
            fill = gray(30) if v < 100 else gray(225)
            b.append(rect(ox + c * cs, oy + r * cs, cs, cs, extra=f' fill="{fill}" stroke="rgb(140,140,140)" stroke-width="0.5"'))
            b.append(t(ox + c * cs + cs / 2, oy + r * cs + 24, v, "mono t-s " + ("t-paper" if v < 100 else "t-ink"), "middle"))
    b.append(rect(ox, oy + cs, cs * 3, cs * 3, "acc-s", 2, ' stroke-width="3"'))
    b.append(t(ox, oy + cs * 5 + 24, "dark on the left, bright on the right", "t-mut t-s"))

    kx = 255
    b.append(t(kx, 32, "Filter", "t-l"))
    for r in range(3):
        for c, w in enumerate([-1, 0, 1]):
            x, y = kx + c * cs, oy + cs + r * cs
            b.append(rect(x, y, cs, cs, "soft"))
            b.append(rect(x, y, cs, cs, "acc-s", 0, ' stroke-width="1"'))
            b.append(t(x + cs / 2, y + 24, ("−1" if w < 0 else str(w)), "mono bold t-acc", "middle"))
    b.append(t(kx, oy + cs * 5 + 24, "nine weights", "t-mut t-s"))

    cx = 420
    b.append(t(cx, 32, "Multiply each pair, then add", "t-l"))
    lines = [
        ("row 1:", "(−1 × 10) + (0 × 10) + (1 × 200) = 190"),
        ("row 2:", "(−1 × 10) + (0 × 10) + (1 × 200) = 190"),
        ("row 3:", "(−1 × 10) + (0 × 10) + (1 × 200) = 190"),
    ]
    for i, (a, s) in enumerate(lines):
        y = oy + cs + 14 + i * 26
        b.append(t(cx, y, a, "t-faint t-s"))
        b.append(t(cx + 44, y, s, "mono t-s"))
    y = oy + cs + 14 + 3 * 26 + 10
    b.append(line(cx, y - 14, cx + 290, y - 14, "rule-s"))
    b.append(t(cx, y + 6, "total = 570", "mono bold t-acc t-l"))
    b.append(t(cx + 130, y + 6, "big number: an edge", "t-acc"))
    b.append(t(cx, y + 44, "Same filter on a flat area (all 200):", "t-mut t-s"))
    b.append(t(cx, y + 64, "(−200 + 0 + 200) × 3 = 0", "mono t-s"))
    b.append(t(cx + 190, y + 64, "zero: no edge", "t-mut t-s"))
    save("convolution", svg(W, H, "".join(b)))


# 4. Layers build up from edges to objects ----------------------------------

def fig_layers():
    W, H = 720, 250
    b = []
    pw, gap = 148, 36
    titles = [("Early layers", "edges"), ("Middle layers", "corners and curves"),
              ("Deeper layers", "parts"), ("Last layers", "whole objects")]
    for i, (a, s) in enumerate(titles):
        x = 10 + i * (pw + gap)
        b.append(rect(x, 20, pw, 150, "paper", 8))
        b.append(rect(x, 20, pw, 150, "rule-s", 8))
        b.append(t(x + pw / 2, 198, a, "t-l", "middle"))
        b.append(t(x + pw / 2, 218, s, "t-mut", "middle"))
        if i < 3:
            b.append(arrow(x + pw + 8, 95, x + pw + gap - 8, 95))
    # edges
    x = 10
    for (x1, y1, x2, y2) in [(30, 45, 70, 45), (95, 40, 95, 80), (30, 100, 60, 130), (85, 140, 130, 110),
                             (110, 50, 140, 50), (40, 150, 40, 120), (75, 95, 120, 95)]:
        b.append(line(x + x1 - 15, y1, x + x2 - 15, y2, "acc-s", ' stroke-width="3" stroke-linecap="round"'))
    # corners and curves
    x = 10 + pw + gap
    b.append(f'<polyline points="{x+25},{60} {x+25},{35} {x+55},{35}" class="acc-s" stroke-width="3" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M{x+80},{75} a28,28 0 0 1 50,-10" class="acc-s" stroke-width="3" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M{x+25},{140} a30,30 0 0 0 45,10" class="acc-s" stroke-width="3" fill="none" stroke-linecap="round"/>')
    b.append(f'<polyline points="{x+95},{110} {x+125},{110} {x+125},{145}" class="acc-s" stroke-width="3" fill="none" stroke-linecap="round"/>')
    b.append(f'<circle cx="{x+60}" cy="{100}" r="10" class="acc-s" stroke-width="3"/>')
    # parts: wheel, plate, headlight
    x = 10 + 2 * (pw + gap)
    b.append(f'<circle cx="{x+45}" cy="60" r="24" class="acc-s" stroke-width="3"/><circle cx="{x+45}" cy="60" r="9" class="acc-s" stroke-width="2"/>')
    b.append(rect(x + 80, 45, 56, 26, "acc-s", 3, ' stroke-width="2.5"'))
    b.append(t(x + 108, 63, "A 123", "mono t-s t-acc bold", "middle"))
    b.append(f'<ellipse cx="{x+50}" cy="130" rx="26" ry="13" class="acc-s" stroke-width="3"/>')
    b.append(t(x + 108, 125, "A", "t-xl t-acc", "middle"))
    b.append(t(x + 128, 140, "7", "t-xl t-acc", "middle"))
    # whole object
    x = 10 + 3 * (pw + gap)
    b.append(car_front(x + 14, 35, 0.6))
    b.append(t(x + pw / 2, 135, "a car with a plate", "t-acc t-s bold", "middle"))
    save("layers", svg(W, H, "".join(b)))


# 5. One artificial neuron ---------------------------------------------------

def fig_neuron():
    W, H = 720, 290
    b = []
    ins = [(0.9, "2.0"), (0.2, "−1.0"), (0.5, "0.5")]
    sx, sy = 330, 120
    for i, (v, w) in enumerate(ins):
        y = 50 + i * 70
        b.append(line(112, y, sx - 32, sy, "mut-s"))
        mx, my = (112 + sx - 32) / 2, (y + sy) / 2
        b.append(rect(mx - 30, my - 13, 60, 22, "fig-bg", 4))
        b.append(t(mx, my + 3, f"× {w}", "mono t-acc bold", "middle"))
        b.append(f'<circle cx="85" cy="{y}" r="26" class="paper"/><circle cx="85" cy="{y}" r="26" class="ink"/>')
        b.append(t(85, y + 5, v, "mono bold", "middle"))
    b.append(t(85, 252, "inputs", "t-mut", "middle"))
    b.append(t(205, 252, "weights (learned)", "t-acc", "middle"))
    b.append(f'<circle cx="{sx}" cy="{sy}" r="32" class="soft"/><circle cx="{sx}" cy="{sy}" r="32" class="acc-s"/>')
    b.append(t(sx, sy + 8, "Σ", "t-xl", "middle"))
    b.append(t(sx, sy + 56, "add up,", "t-mut", "middle"))
    b.append(t(sx, sy + 74, "plus bias −0.5", "t-mut", "middle"))
    b.append(arrow(sx + 34, sy, 440, sy))
    b.append(t(400, sy - 10, "1.35", "mono t-s", "middle"))
    # ReLU box with mini graph
    bx, by = 446, 70
    b.append(rect(bx, by, 110, 100, "paper", 6))
    b.append(rect(bx, by, 110, 100, "ink", 6))
    b.append(line(bx + 15, by + 75, bx + 95, by + 75, "faint-s"))
    b.append(line(bx + 55, by + 20, bx + 55, by + 85, "faint-s"))
    b.append(f'<polyline points="{bx+15},{by+75} {bx+55},{by+75} {bx+92},{by+30}" class="acc-s" stroke-width="2.5" fill="none"/>')
    b.append(t(bx + 55, by + 124, "ReLU", "t-l", "middle"))
    b.append(t(bx + 55, by + 142, "negative becomes 0", "t-mut t-s", "middle"))
    b.append(arrow(bx + 112, sy, 620, sy))
    b.append(f'<circle cx="654" cy="{sy}" r="30" class="soft"/><circle cx="654" cy="{sy}" r="30" class="acc-s"/>')
    b.append(t(654, sy + 5, "1.35", "mono bold", "middle"))
    b.append(t(654, sy + 52, "output", "t-mut", "middle"))
    b.append(t(360, 280, "0.9 × 2.0  +  0.2 × (−1.0)  +  0.5 × 0.5  −  0.5  =  1.35", "mono t-mut", "middle"))
    save("neuron", svg(W, H, "".join(b)))


# 6. Gradient descent --------------------------------------------------------

def fig_descent():
    W, H = 720, 320
    b = []
    X = lambda u: 360 + u * 100
    Y = lambda u: 262 - u * u * 23
    pts = " ".join(f"{X(u/20):.1f},{Y(u/20):.1f}" for u in range(-60, 61))
    b.append(line(50, 270, 680, 270, "faint-s"))
    b.append(line(50, 270, 50, 30, "faint-s"))
    b.append(t(60, 36, "loss (how wrong the model is)", "t-mut t-s"))
    b.append(t(680, 292, "the value of one weight", "t-mut t-s", "end"))
    b.append(f'<polyline points="{pts}" class="ink" fill="none" stroke-width="2"/>')
    u = -2.6
    eta = 0.3
    steps = [u]
    for _ in range(4):
        u = u - eta * 2 * u
        steps.append(u)
    for i in range(len(steps) - 1):
        a, c = steps[i], steps[i + 1]
        mx = (X(a) + X(c)) / 2
        top = min(Y(a), Y(c)) - 26 - (8 if i == 0 else 0)
        b.append(f'<path d="M{X(a):.1f},{Y(a)-12:.1f} Q{mx:.1f},{top:.1f} {X(c):.1f},{Y(c)-12:.1f}" class="acc-s dash" fill="none" stroke-width="1.5"/>')
    for i, s in enumerate(steps):
        b.append(f'<circle cx="{X(s):.1f}" cy="{Y(s)-7:.1f}" r="7" class="acc"/>')
        b.append(t(X(s), Y(s) + 16, f"{i+1}", "t-s t-acc bold", "middle"))
    b.append(t(X(steps[0]) + 18, Y(steps[0]) - 22, "start: random weight, very wrong", "t-s"))
    b.append(t(X(steps[0]) + 18, Y(steps[0]) - 6, "steep slope, so a big step", "t-s t-mut"))
    b.append(t(X(0) + 60, Y(0) - 96, "near the bottom the slope is gentle,", "t-s t-mut"))
    b.append(t(X(0) + 60, Y(0) - 80, "so the steps get smaller on their own", "t-s t-mut"))
    b.append(t(X(0), Y(0) + 34, "the lowest loss: the best value for this weight", "t-s t-acc", "middle"))
    save("descent", svg(W, H, "".join(b)))


# 7. YOLO grid on a gate scene ---------------------------------------------

def fig_yolo():
    W, H = 720, 420
    b = []
    gx0, gy0, gx1, gy1 = 30, 20, 690, 380
    b.append(rect(gx0, gy0, gx1 - gx0, gy1 - gy0, "paper", 4))
    b.append(line(gx0, 352, gx1, 352, "mut-s"))
    # barrier and camera
    b.append(rect(626, 150, 12, 202, "ink", 2))
    b.append(rect(612, 330, 40, 22, "ink", 2))
    for i in range(6):
        x = 516 + i * 18
        b.append(rect(x, 238, 18, 10, "warm" if i % 2 == 0 else "paper"))
    b.append(rect(516, 238, 110, 10, "ink"))
    b.append(rect(600, 126, 48, 20, "ink", 3))
    b.append(f'<circle cx="604" cy="136" r="5" class="ink-f"/>')
    b.append(t(624, 118, "camera", "t-s t-mut", "middle"))
    # car
    cx, cy, s = 175, 128, 1.6
    b.append(car_front(cx, cy, s, "A 12345"))
    # grid
    cols, rows = 9, 6
    cw, ch = (gx1 - gx0) / cols, (gy1 - gy0) / rows
    car_c = (cx + 100 * s, cy + 70 * s)
    ci, ri = int((car_c[0] - gx0) // cw), int((car_c[1] - gy0) // ch)
    b.append(rect(gx0 + ci * cw, gy0 + ri * ch, cw, ch, "soft"))
    for i in range(1, cols):
        b.append(line(gx0 + i * cw, gy0, gx0 + i * cw, gy1, "faint-s dash"))
    for j in range(1, rows):
        b.append(line(gx0, gy0 + j * ch, gx1, gy0 + j * ch, "faint-s dash"))
    b.append(rect(gx0, gy0, gx1 - gx0, gy1 - gy0, "faint-s", 4))
    b.append(f'<circle cx="{car_c[0]:.1f}" cy="{car_c[1]:.1f}" r="5" class="acc"/>')
    # boxes
    x1, y1, x2, y2 = cx - 4, cy + 12, cx + 200 * s + 4, cy + 140 * s + 4
    b.append(rect(x1, y1, x2 - x1, y2 - y1, "acc-s", 2, ' stroke-width="3"'))
    b.append(rect(x1 - 1.5, y1 - 24, 96, 24, "acc", 2))
    b.append(t(x1 + 8, y1 - 7, "car  0.94", "t-bg bold"))
    px1, py1 = cx + 68 * s - 5, cy + 95 * s - 5
    px2, py2 = cx + 132 * s + 5, cy + 114 * s + 5
    b.append(rect(px1, py1, px2 - px1, py2 - py1, "warm-s", 2, ' stroke-width="3"'))
    b.append(rect(px2 + 6, py1 + 2, 96, 24, "warm", 2))
    b.append(t(px2 + 14, py1 + 19, "plate  0.91", "t-bg bold"))
    b.append(t(gx0, 404, "The shaded cell holds the centre of the car, so that cell is responsible for predicting the car's box.", "t-mut t-s"))
    save("yolo-grid", svg(W, H, "".join(b)))


# 8. Intersection over Union ----------------------------------------------

def fig_iou():
    W, H = 720, 290
    b = []
    ax, ay, aw, ah = 60, 50, 200, 140
    bx, by = 110, 85
    b.append(rect(bx, by, aw, ah, "paper"))
    b.append(rect(ax, ay, aw, ah, "paper"))
    b.append(rect(bx, by, ax + aw - bx, ay + ah - by, "soft"))
    b.append(rect(ax, ay, aw, ah, "acc-s dash", 0, ' stroke-width="2.5"'))
    b.append(rect(bx, by, aw, ah, "ink", 0, ' stroke-width="2.5"'))
    b.append(t(ax, ay - 12, "model's guess", "t-acc bold"))
    b.append(t(bx + aw, by + ah + 22, "correct box (labelled by a person)", "", "end"))
    b.append(t(bx + (ax + aw - bx) / 2, by + (ay + ah - by) / 2 + 5, "overlap", "t-acc bold", "middle"))
    b.append(t(60, 272, "Each box is 200 × 140 = 28,000 pixels. The overlap is 150 × 105 = 15,750.", "t-mut t-s"))
    # formula
    fx = 390
    b.append(t(fx, 86, "IoU  =", "t-xl"))
    ix = fx + 80
    b.append(rect(ix + 40, 34, 45, 32, "soft"))
    b.append(rect(ix + 40, 34, 45, 32, "acc-s", 0, ' stroke-width="1.5"'))
    b.append(line(ix, 78, ix + 130, 78, "ink"))
    b.append(f'<path d="M{ix+20},{88} h60 v10 h15 v42 h-60 v-10 h-15 z" class="soft"/>')
    b.append(f'<path d="M{ix+20},{88} h60 v10 h15 v42 h-60 v-10 h-15 z" class="acc-s" stroke-width="1.5"/>')
    b.append(t(ix + 145, 55, "the overlap", "t-mut t-s"))
    b.append(t(ix + 145, 114, "all the area", "t-mut t-s"))
    b.append(t(ix + 145, 130, "either box covers", "t-mut t-s"))
    b.append(t(fx, 192, "15,750 ÷ (28,000 + 28,000 − 15,750)", "mono t-s"))
    b.append(t(fx, 214, "= 15,750 ÷ 40,250 = 0.39", "mono bold t-acc"))
    b.append(t(fx, 240, "1.0 means a perfect match, 0 means no overlap", "t-mut t-s"))
    save("iou", svg(W, H, "".join(b)))


# 9. Non-maximum suppression ---------------------------------------------

def plate_drawing(x, y, w=200, h=58, text="A 12345"):
    return (rect(x, y, w, h, "paper", 4) + rect(x, y, w, h, "ink", 4) +
            t(x + w / 2, y + h / 2 + 9, text, "mono t-xl", "middle"))


def fig_nms():
    W, H = 720, 250
    b = []
    b.append(t(40, 30, "Before: four guesses for one plate", "t-l"))
    b.append(plate_drawing(70, 95))
    boxes = [(62, 86, 216, 76, "0.91", "acc-s", ""), (78, 80, 212, 82, "0.87", "faint-s", " dash"),
             (52, 100, 200, 66, "0.62", "faint-s", " dash"), (88, 92, 210, 72, "0.55", "faint-s", " dash")]
    for (x, y, w, h, sc, cls, d) in boxes:
        b.append(rect(x, y, w, h, cls + d, 2, ' stroke-width="2"'))
    b.append(t(62, 80, "0.91", "mono t-acc bold t-s"))
    b.append(t(292, 78, "0.87", "mono t-faint t-s", "end"))
    b.append(t(48, 182, "0.62", "mono t-faint t-s"))
    b.append(t(300, 178, "0.55", "mono t-faint t-s", "end"))
    b.append(arrow(330, 125, 400, 125))
    b.append(t(365, 108, "keep the best,", "t-s t-mut", "middle"))
    b.append(t(365, 152, "drop the overlaps", "t-s t-mut", "middle"))
    b.append(t(430, 30, "After: one answer", "t-l"))
    b.append(plate_drawing(470, 95))
    b.append(rect(462, 86, 216, 76, "acc-s", 2, ' stroke-width="2.5"'))
    b.append(t(462, 80, "0.91", "mono t-acc bold t-s"))
    b.append(t(40, 232, "Any box that overlaps the winner by more than a set amount (an IoU of 0.5, say) is thrown away.", "t-mut t-s"))
    save("nms", svg(W, H, "".join(b)))


# 10. The pipeline -----------------------------------------------------------

def fig_pipeline():
    W, H = 720, 190
    b = []
    steps = [("Camera at", "the gate"), ("YOLO finds the", "vehicle and plate"), ("Crop the", "plate pixels"),
             ("EasyOCR reads", "the characters"), ("Plate number", "and colour")]
    bw, gap, x0 = 118, 22, 21
    for i, (a, s) in enumerate(steps):
        x = x0 + i * (bw + gap)
        last = i == len(steps) - 1
        b.append(rect(x, 50, bw, 78, "soft" if last else "paper", 8))
        b.append(rect(x, 50, bw, 78, "acc-s" if last else "ink", 8, ' stroke-width="1.5"'))
        b.append(t(x + bw / 2, 84, a, "t-s bold", "middle"))
        b.append(t(x + bw / 2, 102, s, "t-s", "middle"))
        b.append(t(x + bw / 2, 34, f"{i+1}", "mono t-faint t-s", "middle"))
        if not last:
            b.append(arrow(x + bw + 3, 89, x + bw + gap - 3, 89))
    b.append(t(360, 170, "Steps 2 to 4 are the heavy maths. Moving them from the cloud to a GPU next to the gate cut the time per vehicle.", "t-mut t-s", "middle"))
    save("pipeline", svg(W, H, "".join(b)))


# 11. Latency -------------------------------------------------------------

def fig_latency():
    W, H = 720, 200
    b = []
    x0, scale = 150, 40  # px per second
    rows = [("In the cloud", 11, None), ("Local GPU PC", 3, 4)]
    for i, (name, a, c) in enumerate(rows):
        y = 40 + i * 58
        b.append(t(x0 - 14, y + 22, name, "bold", "end"))
        if c is None:
            b.append(rect(x0, y, a * scale, 32, "warm", 4))
            b.append(t(x0 + a * scale + 10, y + 22, "about 11 s", "mono bold"))
        else:
            b.append(rect(x0, y, c * scale, 32, "soft", 4))
            b.append(rect(x0, y, a * scale, 32, "acc", 4))
            b.append(t(x0 + c * scale + 10, y + 22, "3 to 4 s", "mono bold t-acc"))
    ay = 150
    b.append(line(x0, ay, x0 + 12 * scale, ay, "faint-s"))
    for s in range(0, 13, 2):
        b.append(line(x0 + s * scale, ay, x0 + s * scale, ay + 5, "faint-s"))
        b.append(t(x0 + s * scale, ay + 20, f"{s} s", "mono t-s t-faint", "middle"))
    b.append(t(x0, 192, "Time to process one vehicle", "t-s t-mut"))
    save("latency", svg(W, H, "".join(b)))


# 12. How the OCR reads a strip (CTC) ---------------------------------------

def fig_ctc():
    W, H = 720, 330
    b = []
    seq = ["A", "A", None, "5", None, "0", "0", None, "0", None, "3", "3", None, "3"]
    n = len(seq)
    tw = 40
    x0 = (W - n * tw) / 2
    # the plate strip, sliced into columns
    b.append(t(x0, 28, "1. The plate is cut into thin vertical slices", "t-l"))
    b.append(rect(x0, 42, n * tw, 52, "paper", 4))
    b.append(rect(x0, 42, n * tw, 52, "ink", 4))
    glyph_x = {"A": 1.0, "5": 3.5, "0a": 6.0, "0b": 8.5, "3a": 11.0, "3b": 13.5}
    for k, gx in glyph_x.items():
        b.append(t(x0 + gx * tw, 80, k[0], "mono", "middle", ' style="font-size:34px"'))
    for i in range(1, n):
        b.append(line(x0 + i * tw, 42, x0 + i * tw, 94, "faint-s dot-line"))
    b.append(t(x0, 124, "2. The model guesses one character per slice (an empty box means \"blank\")", "t-l"))
    for i, ch in enumerate(seq):
        x = x0 + i * tw
        if ch is None:
            b.append(rect(x + 7, 138, tw - 14, 30, "faint-s dash", 4))
        else:
            b.append(rect(x + 7, 138, tw - 14, 30, "soft", 4))
            b.append(t(x + tw / 2, 159, ch, "mono bold t-acc", "middle"))
    b.append(t(x0, 206, "3. Merge repeated neighbours:", "t-l"))
    merged = []
    for ch in seq:
        if merged and merged[-1] == ch:
            continue
        merged.append(ch)
    mx0 = x0 + 250
    for i, ch in enumerate(merged):
        x = mx0 + i * 34
        if ch is None:
            b.append(rect(x + 5, 190, 24, 24, "faint-s dash", 4))
        else:
            b.append(t(x + 17, 208, ch, "mono bold", "middle"))
    b.append(t(x0, 256, "4. Remove the blanks:", "t-l"))
    b.append(t(mx0 + 5, 258, "A50033", "mono bold t-acc", "start", ' style="font-size:24px"'))
    b.append(t(x0, 300, "The blank is what lets the model write \"00\" and \"33\". Without the blank between them,", "t-mut t-s"))
    b.append(t(x0, 318, "the two zeros would merge into one. Missing a blank is a common way for OCR to drop a digit.", "t-mut t-s"))
    save("ctc", svg(W, H, "".join(b)))


# 13. Why Arabic is hard for OCR ---------------------------------------------

def fig_arabic():
    W, H = 720, 360
    b = []
    digits = "٠١٢٣٤٥٦٧٨٩"
    tricky = {0: "a dot", 5: "like 0", 7: "like V", 8: "like Λ", 1: "like 1 or l"}
    cw = 62
    x0 = (W - 10 * cw) / 2
    b.append(t(x0, 28, "Eastern Arabic digits, with the Western digit under each one", "t-l"))
    for i, d in enumerate(digits):
        x = x0 + i * cw
        hot = i in tricky
        b.append(rect(x + 4, 44, cw - 8, 60, "warm-soft" if hot else "paper", 6))
        b.append(rect(x + 4, 44, cw - 8, 60, "warm-s" if hot else "rule-s", 6, ' stroke-width="1.2"'))
        b.append(t(x + cw / 2, 88, d, "ar", "middle", ' style="font-size:34px"'))
        b.append(t(x + cw / 2, 126, str(i), "mono t-mut", "middle"))
        if hot:
            b.append(t(x + cw / 2, 146, tricky[i], "t-s t-warm", "middle"))
    b.append(t(x0, 180, "Letters that differ only by their dots", "t-l"))
    letters = [("ب", "b", "one dot", "below"), ("ت", "t", "two dots", "above"),
               ("ث", "th", "three dots", "above"), ("ن", "n", "one dot", "above")]
    lw = 150
    for i, (l, tr, n1, n2) in enumerate(letters):
        x = x0 + i * lw
        b.append(rect(x + 4, 196, lw - 18, 96, "paper", 6))
        b.append(rect(x + 4, 196, lw - 18, 96, "rule-s", 6))
        b.append(t(x + 42, 262, l, "ar", "middle", ' style="font-size:50px"'))
        b.append(t(x + 80, 236, f"“{tr}”", "bold"))
        b.append(t(x + 80, 256, n1, "t-s t-mut"))
        b.append(t(x + 80, 272, n2, "t-s t-mut"))
    b.append(t(x0, 322, "A speck of dirt can add a dot. A reflection can erase one. Either way the letter changes.", "t-mut"))
    b.append(t(x0, 344, "And Arabic text runs right to left, while the numbers inside it run left to right.", "t-mut"))
    save("arabic", svg(W, H, "".join(b)))


# 14. Glare and clipping ------------------------------------------------------

def fig_glare():
    W, H = 720, 320
    defs = ('<radialGradient id="glow" cx="50%" cy="50%" r="50%">'
            '<stop offset="0%" stop-color="#ffffff" stop-opacity="1"/>'
            '<stop offset="35%" stop-color="#fffbe6" stop-opacity="0.97"/>'
            '<stop offset="70%" stop-color="#fff3c4" stop-opacity="0.55"/>'
            '<stop offset="100%" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>'
            '<clipPath id="plateclip"><rect x="40" y="110" width="260" height="76" rx="5"/></clipPath>')
    b = []
    b.append(t(40, 30, "At night, at the gate", "t-l"))
    b.append(rect(20, 46, 300, 200, extra=' fill="#22252b" rx="8" class="photo"'))
    b.append('<g class="photo">')
    b.append(rect(40, 110, 260, 76, extra=' fill="#f4f4ef" rx="5"'))
    b.append(f'<text x="170" y="163" text-anchor="middle" class="mono" style="font-size:40px;fill:#1d1c1a">A 12345</text>')
    b.append('<g clip-path="url(#plateclip)"><circle cx="230" cy="146" r="80" fill="url(#glow)"/></g>')
    b.append('<circle cx="60" cy="74" r="34" fill="url(#glow)"/><circle cx="282" cy="74" r="34" fill="url(#glow)"/>')
    b.append("</g>")
    b.append(t(40, 270, "The last digits sit under a reflection.", "t-mut t-s"))
    b.append(t(40, 288, "Every pixel there is pure white: 255, 255, 255.", "t-mut t-s"))
    # clipping graph
    gx, gy, gw, gh = 400, 50, 280, 190
    b.append(line(gx, gy + gh, gx + gw, gy + gh, "faint-s"))
    b.append(line(gx, gy + gh, gx, gy - 6, "faint-s"))
    b.append(t(gx - 8, gy + 4, "255", "mono t-s t-faint", "end"))
    b.append(t(gx - 8, gy + gh + 4, "0", "mono t-s t-faint", "end"))
    b.append(line(gx, gy, gx + gw, gy, "rule-s dash"))
    knee = gx + gw * 0.48
    b.append(f'<polyline points="{gx},{gy+gh} {knee:.1f},{gy} {gx+gw},{gy}" class="warm-s" stroke-width="3" fill="none"/>')
    b.append(line(knee, gy, gx + gw * 0.72, gy - 34, "faint-s dash"))
    b.append(t(gx + gw, gy - 38, "how bright it really was", "t-s t-faint", "end"))
    b.append(t(knee + 10, gy + 22, "everything past here is", "t-s t-warm"))
    b.append(t(knee + 10, gy + 38, "saved as the same 255", "t-s t-warm"))
    b.append(t(gx, gy + gh + 26, "how much light hits the sensor", "t-s t-mut"))
    b.append(t(gx + 8, gy - 14, "pixel value saved", "t-s t-mut"))
    save("glare", svg(W, H, "".join(b), defs))


if __name__ == "__main__":
    fig_pixels()
    fig_rgb()
    fig_convolution()
    fig_layers()
    fig_neuron()
    fig_descent()
    fig_yolo()
    fig_iou()
    fig_nms()
    fig_pipeline()
    fig_latency()
    fig_ctc()
    fig_arabic()
    fig_glare()
