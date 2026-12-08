"""Adjustable tropical bamboo party limbo game set with twin poles and striped crossbar."""
import sand3d as s3d

OAK = ("oak", "#C8A97E")
PINK = ("painted_metal", "#EC4899")
TEAL = ("painted_metal", "#14B8A6")
DARK = ("painted_metal", "#1E293B")


def build():
    parts = []
    with s3d.facets(8):
        for side, px in [("left", -740), ("right", 740)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"weighted_base_{side}", 170, 48), *DARK), x=px, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bamboo_pole_{side}", 48, 1472), *OAK), x=px, z=48))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"notch_peg_{side}", 24, 110), *TEAL), x=px, y=-45, z=1320, rx=90))

        # Striped pink crossbar suspended between poles at z=1320
        for idx, sx in enumerate([-600, -300, 0, 300, 600]):
            mat = PINK if idx % 2 == 0 else TEAL
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"crossbar_seg_{idx}", 44, 300), *mat), x=sx - 150, z=1320, ry=90))

    return s3d.assembly("party_limbo_pole_tiki_stand", *parts)
