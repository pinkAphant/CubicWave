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
        for side, sx in [("left", -370), ("right", 370)]:
            foot = s3d.at(s3d.material(s3d.cylinder(f"arch_foot_{side}", 40, 120), *BRASS), x=sx, y=0, z=0)
            post = s3d.at(s3d.material(s3d.cylinder(f"arch_post_{side}", 32, 1220), *BRASS), x=sx, y=0, z=100)
            parts.extend([foot, post])

        arch_top = s3d.at(s3d.material(s3d.torus("arch_crown", 740, 32), *BRASS), z=1388, rx=90)
        parts.append(arch_top)

        # Sheer velvet curtain draped across the arch
        curtain = s3d.at(s3d.material(s3d.box("velvet_curtain", 700, 18, 1180), *VELVET), x=0, y=10, z=120)
        parts.append(curtain)

        # Pink balloon cluster on left post
        for idx, (bx, by, bz, bd) in enumerate([
            (-370, -30, 1080, 140),
            (-320, -50, 1160, 130),
            (-390, 20, 1180, 120),
            (-340, 10, 1260, 120),
        ]):
            balloon = s3d.at(s3d.material(s3d.sphere(f"balloon_{idx}", bd), *PINK), x=bx, y=by, z=bz)
            parts.append(balloon)

        # Neon 'PARTY' sign mounted on curtain
        sign_back = s3d.at(s3d.material(s3d.box("neon_sign_backing", 420, 16, 160), *PINK), x=0, y=-10, z=860)
        sign_neon = s3d.at(s3d.material(s3d.box("neon_party_letters", 360, 12, 90), *NEON), x=0, y=-20, z=895)
        parts.extend([sign_back, sign_neon])

    return s3d.assembly("party_birthday_throne_banner", *parts)
