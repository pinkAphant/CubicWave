"""Giant Ethereal Hourglass Stand 480x480x1120 mm seated at z=0: four-pillared brass frame holding twin conical glass bulbs filled with glowing star-sand."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D8F2F8")
SAND = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(12):
        for i, (px, py) in enumerate(((-200, -200), (200, -200), (-200, 200), (200, 200))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pillar_{i}", 44, 1040), *BRASS), x=px, y=py, z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plinth", 480, 40), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mid_collar", 480, 40), *BRASS), z=540))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 480, 40), *BRASS), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cone("bulb_lower", 220, 500, d2=40), *GLASS), z=580))
        parts.append(s3d.at(s3d.material(s3d.cone("bulb_upper", 40, 460, d2=220), *GLASS), z=620))
        parts.append(s3d.at(s3d.material(s3d.cone("sand_lower", 180, 220, d2=20), *SAND), z=580))
        parts.append(s3d.at(s3d.material(s3d.cone("sand_upper", 20, 180, d2=120), *SAND), z=620))
    return s3d.assembly("arcane_ethereal_hourglass", *parts)
