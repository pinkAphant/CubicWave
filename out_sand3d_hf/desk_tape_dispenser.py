"""Weighted desktop scotch-tape dispenser with amber tape roll and serrated tear bridge."""
import sand3d as s3d

BODY_BLACK = ("glossy_plastic", "#22252A")
TAPE_AMBER = ("glass", "#E6C87A")
HUB_DARK = ("plastic", "#2D3138")
BLADE_STEEL = ("brushed_steel", "#CFD4DA")

W, D, H = 68, 164, 84


def build():
    parts = []
    # Sloped black glossy_plastic saddle base (68 x 164 x 28 at z=0)
    base = s3d.at(s3d.material(s3d.box("dispenser_base", 68, 164, 26), *BODY_BLACK), x=0, y=0, z=0)
    # Left & right side cheeks cradling the tape roll bay at rear (+Y)
    cheek_l = s3d.at(s3d.material(s3d.box("saddle_cheek_left", 14, 92, 56), *BODY_BLACK), x=-27, y=36, z=26)
    cheek_r = s3d.at(s3d.material(s3d.box("saddle_cheek_right", 14, 92, 56), *BODY_BLACK), x=27, y=36, z=26)
    # Front sloped nose & serrated steel tear bridge
    nose = s3d.at(s3d.material(s3d.box("dispenser_front_nose", 64, 48, 28), *BODY_BLACK), x=0, y=-54, z=24)
    blade = s3d.at(s3d.material(s3d.box("serrated_tear_bridge", 56, 16, 12), *BLADE_STEEL), x=0, y=-72, z=48)
    parts.extend([base, cheek_l, cheek_r, nose, blade])

    # Removable-look plastic hub wheel + translucent amber cylindrical tape roll
    with s3d.facets(10):
        hub = s3d.at(
            s3d.material(s3d.cylinder("tape_hub_wheel", 38, 44), *HUB_DARK),
            x=-22, y=34, z=54, ry=90,
        )
        tape_roll = s3d.at(
            s3d.material(s3d.cylinder("amber_tape_roll", 60, 32), *TAPE_AMBER),
            x=-16, y=34, z=54, ry=90,
        )
        parts.extend([hub, tape_roll])

    return s3d.assembly("desk_tape_dispenser", *parts)
