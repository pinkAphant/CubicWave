"""Rooftop industrial military_od water tower seated at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
WOOD = ("oak", "#6E4E32")


def build():
    parts = []
    with s3d.facets(8):
        # 4 braced steel legs at z=0..1200
        for i, (lx, ly) in enumerate(((-480, -480), (480, -480), (-480, 480), (480, 480))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 90, 90, 1200), *GUNMETAL), x=lx, y=ly, z=0))
        # Cross braces
        parts.append(s3d.at(s3d.material(s3d.box("brace_f", 960, 40, 40), *GUNMETAL), y=-480, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_b", 960, 40, 40), *GUNMETAL), y=480, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_l", 40, 960, 40), *GUNMETAL), x=-480, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_r", 40, 960, 40), *GUNMETAL), x=480, z=600))
        # Platform deck at z=1200..1240
        parts.append(s3d.at(s3d.material(s3d.box("platform", 1600, 1600, 40), *GUNMETAL), z=1200))
        # Octagonal wooden stave tank at z=1240..2100
        parts.append(s3d.at(s3d.material(s3d.cylinder("stave_tank", 1240, 860), *WOOD), z=1240))
        # Olive drab conical cap at z=2100..2400
        parts.append(s3d.at(s3d.material(s3d.cone("conical_cap", 1360, 300, d2=80), *OLIVE), z=2100))
    return s3d.assembly("roof_mil_water_tower", *parts)
