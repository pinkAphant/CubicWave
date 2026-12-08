"""Camouflaged wasteland sniper blind with canvas tarp, rifle rest, and visor."""
import sand3d as s3d

STEEL = ("steel", "#44484C")
CANVAS = ("fabric", "#6E7454")
PINE = ("pine", "#886A48")


def build():
    parts = []
    # Welded steel tubular frame (1600 x 1300 x 2100)
    for sx in (-770, 770):
        for sy in (-620, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, 2040), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_f", 1600, 60, 60), *STEEL), y=-620, z=2040))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_b", 1600, 60, 60), *STEEL), y=620, z=2040))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_l", 60, 1300, 60), *STEEL), x=-770, z=2040))
    parts.append(s3d.at(s3d.material(s3d.box("top_frame_r", 60, 1300, 60), *STEEL), x=770, z=2040))

    # Olive canvas tarp roof and side skirts
    parts.append(s3d.at(s3d.material(s3d.box("tarp_roof", 1600, 1300, 40), *CANVAS), z=2060))
    parts.append(s3d.at(s3d.material(s3d.box("tarp_back", 1520, 24, 1200), *CANVAS), y=620, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("tarp_left", 24, 1240, 1200), *CANVAS), x=-770, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("tarp_right", 24, 1240, 1200), *CANVAS), x=770, z=840))

    # Angled front pine rifle rest
    parts.append(s3d.at(s3d.material(s3d.box("rifle_rest", 1480, 220, 40), *PINE), y=-540, z=920, rx=12))
    # Corrugated sunshade visor over front
    parts.append(s3d.at(s3d.material(s3d.box("sun_visor", 1600, 320, 30), *STEEL), y=-620, z=1860, rx=-18))

    return s3d.assembly("scrap_fort_sniper_blind", *parts)
