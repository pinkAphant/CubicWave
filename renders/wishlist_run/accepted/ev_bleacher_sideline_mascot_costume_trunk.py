"""Oversized wheeled team equipment trunk with hinged lid, brass latches, and corner bumpers."""
import sand3d as s3d

RED = ("painted_metal", "#D83228")
BRASS = ("brass", "#D8A84E")
STEEL = ("steel", "#343A40")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # 4 caster wheels at z=0..120
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-480, -280), (480, -280), (-480, 280), (480, 280))):
            wheel = s3d.at(s3d.cylinder(f"trunk_caster_{i}", 120, 48), x=wx - 24, y=wy, z=60, ry=90)
            parts.append(s3d.material(wheel, *RUBBER))

    # Main trunk body (1180 x 780 x 680 at z=120..800)
    body = s3d.at(s3d.box("trunk_body", 1180, 780, 680), z=120)
    parts.append(s3d.material(body, *RED))

    # Hinged lid (z=800..880)
    lid = s3d.at(s3d.box("trunk_lid", 1180, 780, 80), z=800)
    parts.append(s3d.material(lid, *RED))

    # Brass latches on front (-Y)
    for i, lx in enumerate((-360, 360)):
        latch = s3d.at(s3d.box(f"trunk_latch_{i}", 48, 24, 110), x=lx, y=-398, z=730)
        parts.append(s3d.material(latch, *BRASS))

    # Corner bumpers (8 vertical steel corner strips)
    for i, (bx, by) in enumerate(((-570, -370), (570, -370), (-570, 370), (570, 370))):
        bumper = s3d.at(s3d.box(f"trunk_bumper_{i}", 40, 40, 760), x=bx, y=by, z=120)
        parts.append(s3d.material(bumper, *STEEL))

    return s3d.assembly("ev_bleacher_sideline_mascot_costume_trunk", *parts)
