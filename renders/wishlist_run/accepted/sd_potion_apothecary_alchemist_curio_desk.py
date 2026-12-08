"""Halloween alchemist hutch desk with sliding drawers and glowing specimen jars."""
import sand3d as s3d

OAK = ("oak", "#4E3322")
DARK_OAK = ("walnut", "#362216")
BRASS = ("brass", "#C99A3B")
GLOW = ("light", "#5CFF6E")
GLASS = ("glass", "#D8F5E0")


def build():
    parts = []
    # Trestle desk legs (z=0..740)
    for sx in (-540, 540):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"desk_leg_{sx}_{sy}", 56, 56, 740), *OAK), x=sx, y=sy, z=0))

    # Desk top (z=740..780)
    desktop = s3d.at(s3d.material(s3d.box("desk_top", 1200, 560, 40), *OAK), z=740)
    parts.append(desktop)

    # Two sliding apothecary drawers under desktop
    for side, dx in [("l", -320), ("r", 320)]:
        d_box = s3d.at(s3d.material(s3d.box(f"drawer_{side}_box", 320, 420, 120), *DARK_OAK), x=dx, y=20, z=610)
        d_face = s3d.at(s3d.material(s3d.box(f"drawer_{side}_face", 330, 24, 130), *OAK), x=dx, y=230, z=605)
        d_knob = s3d.at(s3d.material(s3d.box(f"drawer_{side}_knob", 48, 20, 24), *BRASS), x=dx, y=250, z=658)
        grp = s3d.group(f"drawer_{side}_grp", d_box, d_face, d_knob)
        parts.append(s3d.joint(f"drawer_{side}_slide", grp, on=s3d.bbox(desktop, "-Y"), kind="prismatic", axis="-Y", range=(0, 280)))

    # Upper pigeonhole rack (z=780..1520)
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"hutch_side_{sx}", 32, 280, 740), *OAK), x=sx, y=120, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("hutch_back", 1120, 20, 740), *DARK_OAK), y=250, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("hutch_shelf_1", 1120, 260, 24), *OAK), y=120, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("hutch_shelf_2", 1120, 260, 24), *OAK), y=120, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("hutch_crown", 1200, 300, 36), *OAK), y=120, z=1484))

    # Glowing specimen jars on shelves
    with s3d.facets(8):
        for jx in (-360, -120, 120, 360):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_glow_{jx}", 72, 110), *GLOW), x=jx, y=120, z=1044))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_lid_{jx}", 78, 18), *BRASS), x=jx, y=120, z=1154))

    return s3d.assembly("sd_potion_apothecary_alchemist_curio_desk", *parts)
