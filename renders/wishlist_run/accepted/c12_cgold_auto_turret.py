"""Royal cobalt and leaf-gold automated sentry turret on tripod legs."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
STEEL = ("steel", "#2A2E34")
DARK = ("painted_metal", "#181B20")
SENSOR = ("light", "#FFD24A")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -220), (260, -220), (0, 280))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_foot_{i}", 110, 24), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 420), *COBALT), x=lx, y=ly, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 420, 80), *GOLD), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_body", 360, 340), *COBALT), z=500))
        parts.append(s3d.at(s3d.material(s3d.dome("sensor_dome", 280, 160), *SENSOR), z=840))
        parts.append(s3d.at(s3d.material(s3d.box("barrel_bridge", 320, 120, 120), *DARK), y=-180, z=620))
        for i, bx in enumerate((-90, 90)):
            parts.append(s3d.at(s3d.material(s3d.box(f"barrel_{i}", 64, 420, 64), *GOLD), x=bx, y=-360, z=650))
    return s3d.assembly("c12_cgold_auto_turret", *parts)
