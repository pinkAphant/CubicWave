"""Industrial scrap shredder with angled conveyor feed belt and motor hood 2100x1120x1560 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#52626C")
BELT = ("rubber", "#282B2F")
STEEL = ("steel", "#3A3F45")
WARN = ("painted_metal", "#D69E28")
LED = ("light", "#32E85E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("shredder_base", 1040, 1080, 1180), *BODY), x=480, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_top", 920, 920, 380), *WARN), x=480, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("conv_leg_1", 80, 680, 560), *STEEL), x=-860, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("conv_leg_2", 80, 680, 920), *STEEL), x=-220, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("conv_frame", 1240, 640, 120), *STEEL), x=-460, z=840, ry=-24))
    parts.append(s3d.at(s3d.material(s3d.box("conv_belt", 1200, 540, 36), *BELT), x=-460, z=930, ry=-24))
    parts.append(s3d.at(s3d.material(s3d.box("status_led", 54, 24, 54), *LED), x=480, y=-552, z=960))
    return s3d.assembly("recycler_hopper_conveyor", *parts)
