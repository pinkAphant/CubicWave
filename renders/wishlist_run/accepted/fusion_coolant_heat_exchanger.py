"""Shell-and-tube reactor coolant heat exchanger skid with copper elbows."""
import sand3d as s3d

STEEL = ("steel", "#4C5258")
BARREL = ("brushed_steel", "#8C9298")
COPPER = ("copper", "#C67B48")

W, D, H = 1100, 620, 1280


def build():
    parts = []
    # Steel cradle skid seated at z=0
    skid_base = s3d.at(s3d.material(s3d.box("exchanger_skid_base", 1060, 580, 40), *STEEL), z=0)
    parts.append(skid_base)
    for sx in (-420, 420):
        for sy in (-220, 220):
            leg = s3d.at(s3d.material(s3d.box(f"cradle_leg_{sx}_{sy}", 60, 60, 320), *STEEL), x=sx, y=sy, z=40)
            parts.append(leg)

    # Horizontal flanged pressure barrel (d=420, z=360..780)
    with s3d.facets(16):
        barrel = s3d.at(s3d.material(s3d.cylinder("pressure_barrel", 420, 920), *BARREL), x=-460, z=570, ry=90)
        parts.append(barrel)
        for fx in (-480, 460):
            flange = s3d.at(s3d.material(s3d.cylinder(f"barrel_flange_{fx}", 480, 40), *STEEL), x=fx, z=570, ry=90)
            parts.append(flange)

    # Four heavy copper pipe elbows rising to z=1280
    with s3d.facets(16):
        for cx in (-320, -110, 110, 320):
            riser = s3d.at(s3d.material(s3d.cylinder(f"copper_riser_{cx}", 64, 520), *COPPER), x=cx, y=0, z=760)
            elbow = s3d.at(s3d.material(s3d.cylinder(f"copper_elbow_{cx}", 64, 140), *COPPER), x=cx, y=0, z=1248, ry=90)
            parts.extend([riser, elbow])

    return s3d.assembly("fusion_coolant_heat_exchanger", *parts)
