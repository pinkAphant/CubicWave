"""Stylized low-poly event HVAC chiller unit with twin flexible supply duct collars."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#B8C0C8")
DARK_STEEL = ("steel", "#2D323A")
DUCT_DARK = ("plastic", "#24282E")
FAN_GRILLE = ("painted_metal", "#1E2228")


def build():
    parts = []
    # Skid base frame at z=0
    skid_l = s3d.at(s3d.material(s3d.box("skid_rail_l", 80, 980, 80), *DARK_STEEL), x=-575, z=0)
    skid_r = s3d.at(s3d.material(s3d.box("skid_rail_r", 80, 980, 80), *DARK_STEEL), x=575, z=0)
    parts.extend([skid_l, skid_r])

    # Main chiller cabinet (1230 x 780 x 920) seated on skids at z=80
    cabinet = s3d.at(s3d.material(s3d.box("chiller_cabinet", 1230, 780, 920), *PAINTED_METAL), z=80)
    parts.append(cabinet)

    # Twin top exhaust fan shrouds + grilles
    with s3d.facets(8):
        for idx, fx in enumerate((-320, 320)):
            shroud = s3d.at(s3d.material(s3d.box(f"fan_shroud_{idx}", 420, 420, 120), *DARK_STEEL), x=fx, z=1000)
            grille = s3d.at(s3d.material(s3d.cylinder(f"fan_grille_{idx}", 360, 24), *FAN_GRILLE), x=fx, z=1120)
            parts.extend([shroud, grille])

    # Twin flexible 400 mm supply duct collars on front (-Y)
    with s3d.facets(8):
        for idx, dx in enumerate((-340, 340)):
            collar = s3d.at(
                s3d.material(s3d.cylinder(f"supply_duct_collar_{idx}", 400, 200), *DUCT_DARK),
                x=dx, y=-390, z=480, rx=90,
            )
            parts.append(collar)

    return s3d.assembly("ev_event_generator_tent_ac_duct_box", *parts)
