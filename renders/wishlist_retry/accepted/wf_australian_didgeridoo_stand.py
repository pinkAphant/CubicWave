"""Painted eucalyptus didgeridoo on display tripod seated at z=0."""
import sand3d as s3d

BARK = ("bark", "#6B4226")
OCHRE = ("painted_metal", "#D49A3A")
WHITE = ("painted_metal", "#F0EAD6")
STEEL = ("brushed_steel", "#525860")


def build():
    parts = []
    with s3d.facets(12):
        # Display tripod seated at z=0
        for i, ang in enumerate((0, 120, 240)):
            foot = s3d.at(s3d.material(s3d.box(f"tripod_foot_{i}", 24, 220, 24), *STEEL), y=90, z=12, rx=-18, rz=ang)
            parts.append(foot)
        cradle = s3d.at(s3d.material(s3d.cylinder("display_cradle", 140, 48), *STEEL), z=24)
        parts.append(cradle)

        # Tapered hollow didgeridoo tube (380 dia base, 1480 tall)
        tube_outer = s3d.at(s3d.material(s3d.cone("didgeridoo_tube", 380, 1456, d2=110), *BARK), z=0)
        tube_cut = s3d.at(s3d.cylinder("tube_bore_cut", 320, 140), z=-4)
        tube = s3d.cut(tube_outer, tube_cut)
        parts.append(tube)

        # Ochre and white ceremonial rings
        for i, (rz, rd, mat) in enumerate(((220, 352, OCHRE), (680, 280, WHITE), (1120, 196, OCHRE))):
            ring = s3d.at(s3d.material(s3d.cylinder(f"ceremonial_ring_{i}", rd, 24), *mat), z=rz)
            parts.append(ring)

    return s3d.assembly("wf_australian_didgeridoo_stand", *parts)
