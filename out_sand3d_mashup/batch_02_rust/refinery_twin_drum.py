"""Twin-drum crude oil distiller with dual condenser risers 2100x1100x2240 mm."""
import sand3d as s3d

TANK = ("painted_metal", "#525E66")
STEEL = ("steel", "#3A3F45")
PIPE = ("brushed_steel", "#7E868E")
FIRE = ("light", "#FF641E")
VALVE = ("painted_metal", "#D63A2C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_frame", 2100, 1100, 120), *STEEL), z=0))
    with s3d.facets(12):
        for sx in (-520, 460):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{sx}", 720, 1160), *TANK), x=sx, z=420))
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_{sx}", 760, 760, 320), *STEEL), x=sx, z=120))
            parts.append(s3d.at(s3d.material(s3d.tube(f"riser_{sx}", 200, 150, 660), *PIPE), x=sx, z=1580))
    parts.append(s3d.at(s3d.material(s3d.box("cross_pipe", 1040, 110, 110), *PIPE), z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("burner_glow", 420, 120, 180), *FIRE), x=-520, y=-360, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("valve_wheel", 140, 40, 140), *VALVE), x=0, y=-320, z=860))
    return s3d.assembly("refinery_twin_drum", *parts)
