"""Wizard Tower Study Desk 1240x740x1080 mm seated at z=0: carved walnut four-drawer desk with brass pulls, inclined writing slope, stacked spellbooks, quill inkwell, and candle lamp."""
import sand3d as s3d

W, D, H = 1240, 740, 1080
WALNUT = ("walnut", "#523420")
BRASS = ("brass", "#d8a84e")
PAPER = ("fabric", "#efe6d0")
CANDLE = ("light", "#ffd27a")
INK = ("velvet", "#1e2a52")


def build():
    parts = []
    # four turned legs seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"desk_leg_{sx}_{sy}", 70, 70, 700), *WALNUT),
                x=sx * (W / 2 - 60), y=sy * (D / 2 - 60), z=0))
    # desk body with four carved drawer cavities
    body = s3d.at(s3d.material(s3d.box("desk_body", W, D, 120), *WALNUT), z=700)
    cuts = []
    for i, dx in enumerate((-420, -140, 140, 420)):
        cuts.append(s3d.at(s3d.box(f"drawer_cavity_{i}", 240, 560, 80), x=dx, z=720))
    body = s3d.cut(body, *cuts)
    parts.append(body)
    # brass drawer pulls on the front face
    for i, dx in enumerate((-420, -140, 140, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"drawer_pull_{i}", 60, 16, 24), *BRASS),
                            x=dx, y=-D / 2 - 8, z=748))
    # inclined writing slope rising toward the back
    slope = s3d.at(s3d.material(s3d.box("writing_slope", W - 120, 420, 30), *WALNUT),
                    y=120, z=820, rx=-12)
    parts.append(slope)
    # open spellbook pages resting on the slope
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"book_page_{i}", 260, 200, 26), *PAPER),
                            x=sx * 140, y=120, z=845, rx=-12))
    # stacked spellbooks at the back corner
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"spellbook_{i}", 220, 150, 40), *INK),
                            x=-W / 2 + 180, y=D / 2 - 130, z=820 + i * 40, rz=i * 8))
    # quill inkwell
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("inkwell", 90, 110), *INK),
                            x=W / 2 - 170, y=140, z=820))
        parts.append(s3d.at(s3d.material(s3d.cone("quill", 26, 220, d2=6), *PAPER),
                            x=W / 2 - 170, y=140, z=900, ry=18))
        # candle lamp on a brass stand
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle_stand", 120, 30), *BRASS),
                            x=W / 2 - 160, y=-D / 2 + 150, z=820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle", 50, 160), *CANDLE),
                            x=W / 2 - 160, y=-D / 2 + 150, z=850))
    return s3d.assembly("spell_lectern_wizard_desk", *parts)
