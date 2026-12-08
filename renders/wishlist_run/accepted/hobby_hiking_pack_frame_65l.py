"""65-liter expedition hiking backpack standing upright with rolled sleeping pad."""
import sand3d as s3d

FABRIC = ("fabric", "#C94A24")
TRIM = ("fabric", "#2C3036")
FOAM = ("foam", "#42B883")
POLE = ("aluminium", "#B8C0C8")


def build():
    parts = []
    # Main pack body seated at z=0
    body = s3d.chamfer(s3d.material(s3d.box("pack_main_body", 320, 220, 520), *FABRIC), 24)
    parts.append(s3d.at(body, y=20, z=0))

    # Top lid & rolled sleeping pad
    lid = s3d.chamfer(s3d.material(s3d.box("pack_top_lid", 330, 230, 90), *TRIM), 18)
    parts.append(s3d.at(lid, y=20, z=520))

    with s3d.facets(8):
        pad = s3d.material(s3d.cylinder("rolled_sleeping_pad", 110, 360), *FOAM)
        parts.append(s3d.at(pad, x=-185, y=20, z=560, rx=90))

        # Padded hip belt wings
        for side, sx in (("left", -190), ("right", 190)):
            belt = s3d.material(s3d.box(f"hip_belt_{side}", 60, 140, 56), *TRIM)
            parts.append(s3d.at(belt, x=sx, y=20, z=120))

    # Trekking poles strapped to side
    with s3d.facets(6):
        for side, sx in (("left", -155), ("right", 155)):
            pole = s3d.material(s3d.cylinder(f"trekking_pole_{side}", 18, 680), *POLE)
            parts.append(s3d.at(pole, x=sx, y=-115, z=20))

    return s3d.assembly("hobby_hiking_pack_frame_65l", *parts)
