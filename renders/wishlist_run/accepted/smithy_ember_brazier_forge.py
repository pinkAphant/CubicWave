"""Portable Iron Ember Brazier Forge 720x720x940 mm seated at z=0: tripod steel frame,
shallow pan heaped with glowing coals, and a hand blower."""
import sand3d as s3d

STEEL = ("steel", "#2c3038")
PAN = ("steel", "#383e46")
EMBER = ("light", "#ff5218")


def build():
    parts = []
    with s3d.facets(10):
        for i in range(3):
            leg = s3d.at(s3d.cylinder(f"tripod_leg_{i}", 44, 620),
                         x=0, y=250, z=0, rx=-23, rz=i * 120)
            parts.append(s3d.material(leg, *STEEL))
        pan = s3d.at(s3d.cone("ember_pan", 520, 180, d2=720), z=560)
        parts.append(s3d.material(pan, *PAN))
        for i, (cx, cy) in enumerate(((-120, -40), (0, 90), (130, -60), (0, -130))):
            coal = s3d.at(s3d.sphere(f"glowing_coal_{i}", 150), x=cx, y=cy, z=700)
            parts.append(s3d.material(coal, *EMBER))
        blower = s3d.at(s3d.cylinder("hand_blower", 90, 260), x=250, y=-120, z=640, ry=60)
        parts.append(s3d.material(blower, *STEEL))
    return s3d.assembly("smithy_ember_brazier_forge", *parts)
