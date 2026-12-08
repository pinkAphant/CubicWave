"""Balloon-framed birthday photo backdrop arch with sheer curtain and neon sign."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
VELVET = ("velvet", "#FAF7F2")
PINK = ("plastic", "#EC4899")
NEON = ("light", "#FF42A8")
GOLD = ("plastic", "#F5C542")

WIDTH = 780
DEPTH = 420
HEIGHT = 1420


def build():
    parts = []
    # Brass tubular arch stand (780 x 420 x 1420)
    with s3d.facets(8):
        for side, sx in [("left", -360), ("right", 360)]:
            foot = s3d.at(s3d.material(s3d.cylinder(f"arch_foot_{side}", 60, 24), *BRASS), x=sx, y=0, z=0)
            post = s3d.at(s3d.material(s3d.cylinder(f"arch_post_{side}", 36, 1240), *BRASS), x=sx, y=0, z=24)
            parts.extend([foot, post])

        # Top curved arch hoop (spans full 780 mm width)
        arch_pts = []
        for i in range(9):
            ang = 3.14159 * (i / 8.0)
            ax = -372 * (ang / 3.14159 - 0.5)
            az = 1264 + 156 * (ang / 3.14159)
            arch_pts.append((ax, 0, az))
        top_arch = s3d.wire("arch_top_hoop", arch_pts, 36)
        parts.append(s3d.material(top_arch, *BRASS))

    # Sheer velvet curtain draped across the arch
    curtain = s3d.at(s3d.material(s3d.box("sheer_curtain", 680, 16, 1180), *VELVET), x=0, y=12, z=24)
    parts.append(curtain)

    # Pink balloon cluster on left post
    with s3d.facets(8):
        for idx, (bx, by, bz, bd) in enumerate([
            (-360, -20, 1280, 140),
            (-310, -40, 1350, 140),
            (-340, 20, 1350, 140),
        ]):
            balloon = s3d.at(s3d.material(s3d.sphere(f"balloon_{idx}", bd), *PINK), x=bx, y=by, z=bz)
            parts.append(balloon)

    # Neon 'PARTY' sign mounted on top arch
    sign_box = s3d.at(s3d.material(s3d.box("neon_sign_backing", 320, 24, 110), *BRASS), x=0, y=-24, z=1290)
    sign_neon = s3d.at(s3d.material(s3d.box("neon_party_text", 260, 16, 64), *NEON), x=0, y=-34, z=1313)
    parts.extend([sign_box, sign_neon])

    return s3d.assembly("party_birthday_throne_banner", *parts)
