"""Yellow decontamination shower booth with hinged glass door."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
YELLOW = ("painted_metal", "#D4A624")
COPPER = ("copper", "#C47846")
GLASS = ("glass", "#CDE4EA")

W, D, H = 1100, 1100, 2250


def build():
    parts = []
    # Grated steel sump floor pan (1100 x 1100 x 60)
    sump = s3d.at(s3d.material(s3d.box("decon_sump_pan", 1100, 1100, 60), *STEEL), z=0)
    parts.append(sump)

    # Three yellow fiberglass wall panels (back, left, right) up to z=2250
    wall_back = s3d.at(s3d.material(s3d.box("decon_wall_back", 1100, 40, 2190), *YELLOW), y=530, z=60)
    wall_left = s3d.at(s3d.material(s3d.box("decon_wall_left", 40, 1020, 2190), *YELLOW), x=-530, y=-20, z=60)
    wall_right = s3d.at(s3d.material(s3d.box("decon_wall_right", 40, 1020, 2190), *YELLOW), x=530, y=-20, z=60)
    parts.extend([wall_back, wall_left, wall_right])

    # Overhead copper nozzle ring + manifold pipe
    with s3d.facets(12):
        nozzle_ring = s3d.at(s3d.material(s3d.torus("copper_nozzle_ring", 420, 28), *COPPER), z=2120)
        nozzle_stem = s3d.at(s3d.material(s3d.cylinder("nozzle_manifold_pipe", 36, 102), *COPPER), z=2148)
        parts.extend([nozzle_ring, nozzle_stem])

    # Front framed glass door on revolute joint `decon_door_hinge`
    door_frame_l = s3d.at(s3d.material(s3d.box("decon_door_stile_l", 44, 44, 2190), *YELLOW), x=-480, y=-528, z=60)
    door_frame_r = s3d.at(s3d.material(s3d.box("decon_door_stile_r", 44, 44, 2190), *YELLOW), x=480, y=-528, z=60)
    door_rail_t = s3d.at(s3d.material(s3d.box("decon_door_rail_top", 916, 44, 50), *YELLOW), y=-528, z=2200)
    door_rail_b = s3d.at(s3d.material(s3d.box("decon_door_rail_bot", 916, 44, 50), *YELLOW), y=-528, z=60)
    door_glass = s3d.at(s3d.material(s3d.box("decon_door_glass", 916, 16, 2090), *GLASS), y=-528, z=110)
    door_group = s3d.group("decon_door_group", door_frame_l, door_frame_r, door_rail_t, door_rail_b, door_glass)

    door_joint = s3d.joint(
        "decon_door_hinge",
        door_group,
        on=s3d.bbox(wall_left, "+X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 95),
    )
    parts.append(door_joint)

    return s3d.assembly("hazmat_decon_shower_booth", *parts)
