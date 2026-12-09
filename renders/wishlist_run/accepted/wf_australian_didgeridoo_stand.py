"""Painted eucalyptus didgeridoo on display tripod seated at z=0."""
import sand3d as s3d

BARK = ("bark", "#6B4226")
OCHRE = ("painted_metal", "#D49A3A")
WHITE = ("painted_metal", "#F0EAD6")
STEEL = ("steel", "#343A40")


def build():
    with s3d.facets(12):
        # Display tripod seated at z=0
        parts = []
        for i, (lx, ly) in enumerate(((0, 120), (-104, -60), (104, -60))):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 24, 24, 140), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_cradle", 120, 24), *STEEL), z=130))

        # Tapered hollow didgeridoo tube (d=120..96, h=1326)
        tube = s3d.material(s3d.cone("didgeridoo_tube", 120, 1326, d2=96), *BARK)
        bore = s3d.at(s3d.cylinder("didgeridoo_bore", 84, 1340), z=-5)
        tube = s3d.cut(tube, bore)
        tube = s3d.at(tube, z=154)
        parts.append(tube)

        # Ochre and white ceremonial rings
        for i, rz in enumerate((320, 680, 1040, 1340)):
            dia = 120 - int(24 * (rz - 154) / 1326) + 8
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ceremonial_ring_{i}", dia, 24), *(OCHRE if i % 2 == 0 else WHITE)), z=rz))

    return s3d.assembly("wf_australian_didgeridoo_stand", *parts)
