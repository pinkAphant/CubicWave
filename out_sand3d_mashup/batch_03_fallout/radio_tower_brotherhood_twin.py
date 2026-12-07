"""Twin-dish Brotherhood of Steel heavy relay array (2200x1600x5000mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#4A525C")
ACCENT = ("painted_metal", "#B8422A")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 2200, 1600, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_column", 220, 4440), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.dome("dish_1", 1120, 320), *ACCENT), y=-220, z=3600, rx=78))
        parts.append(s3d.at(s3d.material(s3d.dome("dish_2", 920, 260), *ACCENT), x=320, y=120, z=2800, ry=-78))
        parts.append(s3d.at(s3d.material(s3d.sphere("top_beacon", 140), *BEACON), z=4680))
    return s3d.assembly("radio_tower_brotherhood_twin", *parts)
