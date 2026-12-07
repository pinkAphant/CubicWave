"""Concert-ready ebony glossy_plastic baby grand piano (1520x1680x1020mm)."""
import sand3d as s3d

EBONY = ("glossy_plastic", "#191B1F")
BRASS = ("brass", "#D8AE48")
WHITE_KEY = ("glossy_plastic", "#F4F3EE")
BLACK_KEY = ("plastic", "#1E2025")


def build():
    # Grand piano S-curved silhouette extruded 280mm at z=680..960, hollowed inside
    pts = [
        (-760, -840), (760, -840), (760, -320), (540, 120),
        (460, 560), (220, 820), (-260, 840), (-640, 580), (-760, 100),
    ]
    body_outer = s3d.extrude("grand_body_outer", s3d.poly(pts), 280)
    body_cut = s3d.at(s3d.box("grand_body_cut", 1180, 1180, 210), x=0, y=40, z=100)
    body = s3d.at(s3d.material(s3d.cut(body_outer, body_cut), *EBONY), x=0, y=0, z=680)

    # Gilded brass harp soundboard frame + diagonal string ribs inside cavity
    harp = s3d.at(s3d.material(s3d.box("brass_harp_frame", 1100, 1100, 24), *BRASS), x=0, y=40, z=770)
    ribs = [
        s3d.at(s3d.material(s3d.box(f"string_rib_{i+1}", 24, 1060, 18), *BRASS), x=-380 + i * 190, y=40, z=790 + (i % 2) * 2, rz=12)
        for i in range(5)
    ]

    # 3 sturdy tapered legs on brass caster wheels at z=0
    parts = [body, harp, *ribs]
    with s3d.facets(8):
        for name, lx, ly in [("fl", -650, -680), ("fr", 650, -680), ("rear", -240, 660)]:
            caster = s3d.at(s3d.material(s3d.cylinder(f"caster_{name}", 64, 52), *BRASS), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cone(f"leg_{name}", 74, 650, d2=120), *EBONY), x=lx, y=ly, z=48)
            parts.extend([caster, leg])

    # Central 3-pedal brass lyre column
    lyre_col = s3d.at(s3d.material(s3d.box("pedal_lyre_column", 120, 60, 640), *EBONY), x=0, y=-640, z=50)
    lyre_base = s3d.at(s3d.material(s3d.box("pedal_lyre_base", 180, 90, 50), *BRASS), x=0, y=-650, z=0)
    parts.extend([lyre_col, lyre_base])

    # Stepped white/black keyboard + music rack
    white_keys = s3d.at(s3d.material(s3d.box("keyboard_white", 1320, 160, 30), *WHITE_KEY), x=0, y=-740, z=740)
    black_keys = s3d.at(s3d.material(s3d.box("keyboard_black", 1260, 90, 20), *BLACK_KEY), x=0, y=-705, z=768)
    music_rack = s3d.at(s3d.material(s3d.box("music_rack", 680, 24, 160), *EBONY), x=0, y=-540, z=855, rx=-15)
    parts.extend([white_keys, black_keys, music_rack])

    # Hinged key cover fallboard
    fallboard = s3d.at(s3d.material(s3d.box("fallboard_cover", 1340, 30, 100), *EBONY), x=0, y=-820, z=770)
    s3d.joint("fallboard_hinge", fallboard, on=s3d.bbox(body, "-Y+Z"), kind="revolute", axis="X", range=(0, 95))

    # Full contoured top lid with brass prop stick
    lid_plate = s3d.at(s3d.material(s3d.extrude("piano_top_lid", s3d.poly(pts), 28), *EBONY), x=0, y=0, z=964)
    prop_stick = s3d.at(s3d.material(s3d.box("brass_prop_stick", 20, 20, 120), *BRASS), x=580, y=-240, z=900)
    lid_grp = s3d.group("piano_lid_group", lid_plate, prop_stick)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(body, "-X+Z"), kind="revolute", axis="Y", range=(0, 38))

    return s3d.assembly("inst_piano_baby_grand", *parts, fallboard, lid_grp)
