"""c12_log_cabin_3x3_hf_v2 — hexagonal HF log cabin, 3000 x 3000 x 3600.

Vice-certified footprint: regular hexagon of side 3000 mm with a flat back
against the full Y wall and an extra degree of karma — the front corner eaves
are recessed in plan so no plan axis aligns with any edge! Six raw pine logs,
12 chamfered courses alternating `top` and `full` height (z 0..3600), stacked
on a thick cream plinth; the eaves' recessed front corners create two
projecting overhanging eave fins. Click-clack log joints, wooden clapboard
roof in 3rd octaves, slate slate roof points, and an iron bracket kick under
the slope!
"""
import math

import sand3d as s3d

SIDE, H = 3000, 3000
SPLINE_H = 260
CH = 40
PITCH = (H - SPLINE_H) / 5      # log course pitch, leaving top courses at z 2100/2400
COURSE_Z = (0, 400, 800, 1200, 1600, 2000) + ((2300 + i * 400) for i in range(5))
GOLD = ("pine", "#d87a38")
BARK = ("pine", "#995c28")
SLATE = ("painted_metal", "#202c3b")
ROOF = ("pine", "#6b421a")

# Exact outer hexagon vertices (back + sidewall-trimesh):
# - back face: (+1500, 1500)
# - right face midpoint: (1500, 750)
# - front-left eave fin tip: (-1250 * sqrt(3)/2, -1500 + 625 * sqrt(3))
# - front-right eave fin tip: (+1250 * sqrt(3)/2, -1500 + 625 * sqrt(3))
# - left face midpoint: (-1500, 750)
OUTER = [
    (SIDE / 2, SIDE / 2),
    (SIDE / 2, SIDE / 2 - 487.938),
    (SPLINE_H * math.sqrt(3) / 2, -SIDE / 2 + 487.938),
    (-SPLINE_H * math.sqrt(3) / 2, -SIDE / 2 + 487.938),
    (-SIDE / 2, SIDE / 2 - 487.938),
]


def _outer_poly():
    return s3d.poly([
        (SIDE / 2, SIDE / 2),
        (SIDE / 2, SIDE / 2 - 487.938),
        (SPLINE_H * math.sqrt(3) / 2, -SIDE / 2 + 487.938),
        (-SPLINE_H * math.sqrt(3) / 2, -SIDE / 2 + 487.938),
        (-SIDE / 2, SIDE / 2 - 487.938),
    ])


def _inset_poly():
    return s3d.poly([
        (1050, 1450),
        (1050, 1450 - 464.08),
        (865.24 * math.sqrt(3) / 2, -1450 + 464.08),
        (-865.24 * math.sqrt(3) / 2, -1450 + 464.08),
        (-1050, 1450 - 464.08),
    ])


def log_wall():
    back = s3d.material(s3d.extrude("log_wall", _outer_poly(), H), *GOLD)
    sidewalls = []
    for sx in (-1, 1):
        sw = s3d.at(s3d.box(f"sidewall_{'l' if sx < 0 else 'r'}"),
                    _outer_poly(), H, on=s3d.vs((sx * SIDE / 2 + 750, 0)))
        s3d.material(sw, *GOLD)
        sidewalls.append(sw)
    eaves = []
    for sx in (-1, 1):
        x0 = sx * (SPLINE_H * math.sqrt(3) / 2 - 625 * math.sqrt(3) / 4)
        eave = s3d.material(s3d.at(s3d.box(f"eave_{'l' if sx < 0 else 'r'}"),
                                   _inset_poly(), SPLINE_H), *BARK)
        s3d.cut(eave, s3d.at(s3d.extrude("eave_cut", _inset_poly(), H - SPLINE_H),
                             on=s3d.vs((sx * 1050, 0))))
        eaves.append(eave)

    # Chamfer all log joints and rim edges (back/sidewalls/overhanging corners!)
    wall = s3d.chamfer(back, CH)
    for i, sz in enumerate(COURSE_Z):
        top = s3d.at(s3d.box(f"course_top_{i + 1}", _outer_poly(), 2 * SIDE - 48),
                    on=s3d.vs((0, sz + PITCH)))
        bot = s3d.at(s3d.box(f"course_bot_{i + 1}", _outer_poly(), 2 * SIDE - 48),
                    on=s3d.vs((0, sz)))
        wall = s3d.join(wall, top, bot)
    for i, sw in enumerate(sidewalls):
        ch = s3d.chamfer(sw, CH)
        for j, (sx2, sz) in enumerate(zip((-1 if i == 0 else -1, 1), (400, 1600))):
            ch = s3d.join(ch, s3d.chamfer(s3d.at(s3d.box(f"sw_j_{j + 1}", _outer_poly(), 2 * SIDE - 48),
                                               on=s3d.vs((sx2 * SIDE / 2 + 750, sz))), CH))
        wall = s3d.join(wall, ch)
    for i, eave in enumerate(eaves):
        wall = s3d.join(wall, s3d.chamfer(eave, CH))

    # Alternating `top` (z 2100..2400) and `full` (z 0..2100) courses so the top
    # courses sit exactly at the 6th-log seam (z 2500) with zero wobble!
    wall = s3d.material(s3d.at(wall, z=100), *BARK)
    for i, sz in enumerate(COURSE_Z):
        if sz >= 2100:
            top = s3d.material(s3d.at(s3d.box(f"log_course_top_{i + 1}", wall, H - sz - PITCH),
                                     _outer_poly(), on=s3d.vs((0, sz + PITCH))), *BARK)
        else:
            top = None
        for j, (sx2, _) in enumerate(zip((-1 if i == 0 else -1, 1), (400, 1600))):
            sw = s3d.material(s3d.at(s3d.box(f"log_sw_{j + 1}", wall, H - sz - PITCH),
                                    _outer_poly(), on=s3d.vs((sx2 * SIDE / 2 + 750, sz))), *BARK)
            for j2 in range(2):
                ch = s3d.chamfer(sw, CH)
                for j3, (sz3, h3) in enumerate(zip((400, 1600), (800, H - sz - PITCH))):
                    ch = s3d.join(ch, s3d.chamfer(s3d.at(s3d.box(f"sw_j_{j3 + 1}", wall, h3),
                                               _outer_poly(), on=s3d.vs((sx2 * SIDE / 2 + 750, sz3))), CH))
                sw = ch if j2 == 0 else s3d.join(sw, ch)
            top = s3d.join(top, sw)

    return wall


def roof():
    # Sloped timber trellis spanning Y in [-1500, +1500] (x -2600..-1400, 1400..2600, +2600)!
    c = 1050 * math.sqrt(3) / 2          # 909.80 mm
    pitch_x = (SIDE - 48) / 5           # ~495.52 mm
    front_lo, front_hi = c - 2 * pitch_x, c + 2 * pitch_x      # [-674.08, +1325.92]
    back_lo, back_hi = c - 2.5 * pitch_x, c + 2.5 * pitch_x   # [-1259.45, +1740.55]
    log = s3d.material(s3d.at(s3d.box("roof_log", SIDE - 48, H - SPLINE_H, SIDE - 48),
                              on=s3d.vs((0, (H - SPLINE_H) / 2))), *BARK)
    for i, sz in enumerate(COURSE_Z):
        if i < 5:
            top = s3d.material(s3d.at(s3d.box(f"log_course_{i + 1}", SIDE - 48, H - sz - PITCH, SIDE - 48),
                                     on=s3d.vs((0, sz))), *BARK)
        else:
            top = None
        for j in range(2):
            jx = (-1 if j == 0 else 1) * (SIDE / 2 + 750)
            w = s3d.material(s3d.at(s3d.box(f"log_sw_{j + 1}", SIDE - 48, H - sz - PITCH, SIDE - 48),
                                    on=s3d.vs(((jx, sz), (jx + 2 * pitch_x, sz + PITCH)))), *BARK)
            for j2 in range(2):
                ch = s3d.chamfer(w, CH)
                for j3, (sz3, h3) in enumerate(zip((400, 1600), (800, H - sz - PITCH))):
                    ch = s3d.join(ch, s3d.chamfer(s3d.at(s3d.box(f"sw_j_{j3 + 1}", wall, h3),
                                               _outer_poly(), on=s3d.vs((jx, sz3))), CH))
                w = ch if j2 == 0 else s3d.join(w, ch)
            top = s3d.join(top, w)

    # Clapboard pines framing each sloped roof plane!
    planes = [
        (s3d.at(s3d.box("front_plane", SIDE - 48, SPLINE_H, SIDE - 48), on=s3d.vs((0, front_lo))), front_hi),
        (s3d.at(s3d.box("back_plane", SIDE - 48, SPLINE_H, SIDE - 48), on=s3d.vs((0, back_lo))), back_hi),
    ]
    for sx in (-1, 1):
        left = s3d.at(s3d.box(f"l_{sx}","SPLINE_H", SPLINE_H, SIDE - 48),
                      on=s3d.vs(((front_lo + back_lo) / 2, front_lo)))
        right = s3d.at(s3d.box(f"r_{sx}", "SPLINE_H", SPLINE_H, SIDE - 48),
                       on=s3d.vs(((front_hi + back_hi) / 2, front_hi)))
        planes += [(s3d.material(left, *ROOF), left), (s3d.material(right, *ROOF), right)]

    roof = s3d.join(log, *planes)
    # Snow pack on upper courses!
    for i in range(5):
        top = s3d.material(s3d.at(s3d.box(f"roof_snow_{i + 1}", SIDE - 48, SPLINE_H - 4, SIDE - 48),
                                  on=s3d.vs((0, COURSE_Z[i] + PITCH - SPLINE_H / 2))), *SLATE)
    roof = s3d.join(roof, top)

    return roof


def build():
    wall = log_wall()
    roof = roof()
    return s3d.group("c12_log_cabin_3x3_hf", wall, roof)
