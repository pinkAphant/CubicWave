"""Electric tabletop/floor pottery wheel with splash pan, clay vase, and foot pedal (520x620x540 mm)."""
import sand3d as s3d

BODY_BLUE = ("painted_metal", "#2A68C8")
PAN_WHITE = ("plastic", "#F2F2EE")
WHEEL_ALU = ("aluminium", "#D0D6DC")
CLAY = ("ceramic", "#9C5B3B")
PEDAL_BLK = ("rubber", "#222426")
LEG_STEEL = ("steel", "#45494E")


def build():
    parts = []
    # Three rubber-tipped steel legs
    with s3d.facets(12):
        for lx, ly in ((-175, -180), (125, -180), (0, 210)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 42, 260), *LEG_STEEL), x=lx, y=ly, z=0))
    # Blue painted-metal main motor housing
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("motor_housing", 460, 520, 155), *BODY_BLUE), 16), y=10, z=255))
    # Two-piece white plastic splash basin (hollowed)
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.tube("splash_pan_wall", 480, 444, 110), *PAN_WHITE), y=-20, z=405))
        parts.append(s3d.at(s3d.material(s3d.cylinder("splash_pan_floor", 446, 18), *PAN_WHITE), y=-20, z=409))
        # Steel drive shaft connecting motor housing to wheelhead
        parts.append(s3d.at(s3d.material(s3d.cylinder("drive_shaft", 36, 40), *LEG_STEEL), y=-20, z=410))
        # Machined aluminum wheelhead bat
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheelhead_alu", 310, 22), *WHEEL_ALU), y=-20, z=440))
        # Thrown terracotta clay vase on wheelhead (hollowed)
        vase_outer = s3d.at(s3d.material(s3d.cone("clay_vase_outer", 145, 78, d2=108), *CLAY), y=-20, z=462)
        vase_cut = s3d.at(s3d.cone("clay_vase_inner", 105, 68, d2=82), y=-20, z=474)
        parts.append(s3d.cut(vase_outer, vase_cut))
    # Side foot-speed pedal seated on floor at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedal_base", 120, 210, 26), *PEDAL_BLK), x=220, y=-245, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedal_cord", 70, 16, 14), *PEDAL_BLK), x=155, y=-185, z=4))
    parts.append(s3d.at(s3d.material(s3d.wedge("pedal_rocker", 108, 190, 54, top=18), *PEDAL_BLK), x=220, y=-245, z=26))
    return s3d.assembly("hobby_potters_wheel_electric", *parts)
