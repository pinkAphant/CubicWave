"""Quad-helical satellite tracking antenna array on motorized pedestal (860x860x2150 mm)."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
ALU = ("aluminium", "#A2A8AE")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.material(s3d.cylinder("ped_base", 420, 60), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ped_column", 140, 1020), *STEEL), z=60))
        parts.append(s3d.at(s3d.material(s3d.box("az_head", 220, 220, 180), *STEEL), z=1080))
        # Square aluminium ground-plane backing plate
        parts.append(s3d.at(s3d.material(s3d.box("ground_plane", 860, 860, 24), *ALU), z=1260))
        # Four corkscrew copper helical coils at corners
        for cx, cy in ((-260, -260), (260, -260), (-260, 260), (260, 260)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"coil_{cx}_{cy}", 90, 866), *COPPER), x=cx, y=cy, z=1284))
    asm = s3d.assembly("sat_dish_helical_array", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
