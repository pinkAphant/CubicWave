"""Compact aluminium RGB club laser projector box on U-yoke bracket."""
import sand3d as s3d

ALU = ("aluminium", "#3C4248")
DARK = ("plastic", "#1E2228")
GREEN = ("light", "#34E860")


def build():
    parts = []
    # U-yoke bracket seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("yoke_base", 240, 220, 16), *ALU), z=0)
    arm_l = s3d.at(s3d.material(s3d.box("yoke_arm_l", 16, 120, 124), *ALU), x=-112, z=16)
    arm_r = s3d.at(s3d.material(s3d.box("yoke_arm_r", 16, 120, 124), *ALU), x=112, z=16)
    parts.extend([base_plate, arm_l, arm_r])

    # Projector housing + dual aperture lenses
    housing = s3d.at(s3d.material(s3d.box("projector_housing", 208, 140, 84), *DARK), z=36)
    parts.append(housing)

    with s3d.facets(8):
        for side, lx in [("l", -52), ("r", 52)]:
            lens = s3d.at(
                s3d.material(s3d.cylinder(f"laser_lens_{side}", 44, 20), *GREEN),
                x=lx,
                y=-70,
                z=78,
                rx=90,
            )
            parts.append(lens)

    return s3d.assembly("club_laser_projector", *parts)
