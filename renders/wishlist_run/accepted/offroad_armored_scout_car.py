"""Faceted 4x4 armored scout car with roof observation turret."""
import sand3d as s3d

ARMOR = ("steel", "#4C5448")
DARK_ARMOR = ("steel", "#363D34")
GLASS = ("glass", "#243842")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E33")
LIGHT = ("light", "#F5E6B8")

WHEEL_D = 820
WHEEL_W = 280


def build():
    parts = []
    # 4x4 run-flat tires seated at z=0
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-920, -1420), (920, -1420), (-920, 1420), (920, 1420))):
            tire = s3d.at(s3d.material(s3d.cylinder(f"tire_{i}", WHEEL_D, WHEEL_W), *RUBBER), ry=90, x=wx - WHEEL_W // 2, y=wy, z=WHEEL_D // 2)
            parts.append(tire)
            hub = s3d.at(s3d.material(s3d.cylinder(f"hub_{i}", 420, WHEEL_W + 20), *STEEL), ry=90, x=wx - (WHEEL_W + 20) // 2, y=wy, z=WHEEL_D // 2)
            parts.append(hub)

    # Armored hull lower tub (z=320..920)
    hull = s3d.at(s3d.material(s3d.box("hull_lower", 1840, 4320, 600), *ARMOR), z=320)
    parts.append(hull)

    # Angled upper armor cab (z=920..1560)
    cab = s3d.at(s3d.material(s3d.box("hull_upper", 1720, 2200, 640), *ARMOR), y=-180, z=920)
    parts.append(cab)

    # Armored viewport visors on front and sides
    visor_f = s3d.at(s3d.material(s3d.box("visor_front", 1480, 40, 260), *GLASS), y=-1290, z=1180)
    parts.append(visor_f)
    for i, sx in enumerate((-870, 870)):
        visor_s = s3d.at(s3d.material(s3d.box(f"visor_side_{i}", 40, 1600, 240), *GLASS), x=sx, y=-180, z=1180)
        parts.append(visor_s)

    # Front bumper, grille, and headlights
    bumper = s3d.at(s3d.material(s3d.box("front_bumper", 1920, 180, 160), *STEEL), y=-2220, z=360)
    parts.append(bumper)
    for i, hx in enumerate((-620, 620)):
        hl = s3d.at(s3d.material(s3d.box(f"headlight_{i}", 220, 60, 160), *LIGHT), x=hx, y=-2170, z=700)
        parts.append(hl)

    # Side stowage boxes
    for i, sx in enumerate((-980, 980)):
        stow = s3d.at(s3d.material(s3d.box(f"stowage_{i}", 120, 1200, 420), *DARK_ARMOR), x=sx, y=200, z=560)
        parts.append(stow)

    # Roof-mounted observation turret on revolute joint
    with s3d.facets(8):
        turret_ring = s3d.at(s3d.material(s3d.cylinder("turret_ring", 680, 120), *DARK_ARMOR), y=120, z=1560)
        turret_dome = s3d.at(s3d.material(s3d.cylinder("turret_dome", 560, 340), *ARMOR), y=120, z=1680)
        optic = s3d.at(s3d.material(s3d.box("turret_optic", 220, 160, 160), *GLASS), y=-180, z=1780)
        barrel = s3d.at(s3d.material(s3d.cylinder("turret_barrel", 60, 620), *STEEL), rx=90, y=-140, z=1840)
        turret_grp = s3d.group("observation_turret", turret_ring, turret_dome, optic, barrel)
        parts.append(s3d.joint("turret_yaw", turret_grp, on=s3d.bbox(cab, "+Z"), kind="revolute", axis="Z", range=(0, 360)))

    return s3d.assembly("offroad_armored_scout_car", *parts)
