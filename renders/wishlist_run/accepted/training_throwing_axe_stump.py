"""Throwing-Axe Log Target Stand 640x640x1280 mm seated at z=0: pine sawhorse legs cradling an end-grain oak log round with two embedded steel hatchets."""
import sand3d as s3d

PINE = ("pine", "#8E6840")
OAK = ("oak", "#7A5636")
STEEL = ("steel", "#8C96A0")


def build():
    parts = []
    # Four splayed pine sawhorse legs (640 x 640 footprint)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 56, 56, 620), *PINE),
                                x=sx * 292, y=sy * 292, z=0, rx=-sy * 10, ry=sx * 10))
    # Cross cradle beams
    parts.append(s3d.at(s3d.material(s3d.box("cradle_beam", 620, 60, 56), *PINE), z=560))
    # Thick end-grain oak log target (axis along Y, facets(10))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_log", 420, 560), *OAK), y=280, z=820, rx=90))
    # Two embedded steel hatchets
    for hx in (-90, 90):
        parts.append(s3d.at(s3d.material(s3d.box(f"hatchet_blade_{hx}", 110, 16, 140), *STEEL),
                            x=hx, y=-288, z=820))
        parts.append(s3d.at(s3d.material(s3d.box(f"hatchet_handle_{hx}", 26, 26, 220), *PINE),
                            x=hx, y=-296, z=820))
    return s3d.assembly("training_throwing_axe_stump", *parts)
