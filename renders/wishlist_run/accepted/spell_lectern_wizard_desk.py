"""Wizard Tower Study Desk 1240x740x1080 mm seated at z=0: carved walnut four-drawer desk with brass pulls, inclined writing slope, stacked spellbooks, quill inkwell, and candle lamp."""
import sand3d as s3d

W, D, H = 1240, 740, 1080
WALNUT = ("walnut", "#523420")
BRASS = ("brass", "#d8a84e")
PAPER = ("fabric", "#efe6d0")
CANDLE = ("light", "#ffd27a")
INK = ("velvet", "#232a4a")


def build():
    parts = []
    # four turned legs z=0..620
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(s3d.cylinder(f"desk_leg_{sx}_{sy}", 60, 620),
                             x=sx * (W / 2 - 60), y=sy * (D / 2 - 60), z=0)
                parts.append(s3d.material(leg, *WALNUT))
    # desk body z=620..900
    body = s3d.at(s3d.box("desk_body", W, D, 280), z=620)
    parts.append(s3d.material(body, *WALNUT))
    # four drawer fronts with brass pulls on the front face
    for i, dx in enumerate((-420, -140, 140, 420)):
        dr = s3d.at(s3d.box(f"drawer_front_{i}", 240, 20, 200), x=dx, y=-(D / 2 + 10), z=660)
        parts.append(s3d.material(dr, *WALNUT))
        pull = s3d.at(s3d.box(f"drawer_pull_{i}", 60, 16, 24), x=dx, y=-(D / 2 + 26), z=748)
        parts.append(s3d.material(pull, *BRASS))
    # inclined writing slope on the desktop
    slope = s3d.at(s3d.box("writing_slope", 760, 420, 40), x=-120, y=40, z=900, rx=-12)
    parts.append(s3d.material(slope, *WALNUT))
    sheet = s3d.at(s3d.box("spell_sheet", 560, 300, 12), x=-120, y=20, z=930, rx=-12)
    parts.append(s3d.material(sheet, *PAPER))
    # stacked spellbooks on the right
    for i, (bw, bd, bh, col) in enumerate(((220, 160, 44, "#7a2a2a"), (200, 150, 40, "#2a4a6a"), (180, 140, 36, "#3a6a3a"))):
        bk = s3d.at(s3d.box(f"spellbook_{i}", bw, bd, bh), x=420, y=60, z=900 + i * 42)
        parts.append(s3d.material(bk, "plastic", col))
    # quill inkwell
    with s3d.facets(8):
        well = s3d.at(s3d.cylinder("inkwell", 90, 110), x=430, y=-220, z=900)
        parts.append(s3d.material(well, *INK))
        quill = s3d.at(s3d.cone("quill_pen", 26, 220, d2=6), x=430, y=-220, z=990, rx=18)
        parts.append(s3d.material(quill, *PAPER))
        # candle lamp on the left rear corner
        holder = s3d.at(s3d.cylinder("candle_holder", 110, 30), x=-480, y=220, z=900)
        parts.append(s3d.material(holder, *BRASS))
        candle = s3d.at(s3d.cylinder("candle", 44, 150), x=-480, y=220, z=930)
        parts.append(s3d.material(candle, *PAPER))
        flame = s3d.at(s3d.sphere("candle_flame", 40), x=-480, y=220, z=1040)
        parts.append(s3d.material(flame, *CANDLE))
    return s3d.assembly("spell_lectern_wizard_desk", *parts)
