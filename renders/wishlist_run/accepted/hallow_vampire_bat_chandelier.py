"""Gothic wrought-iron bat and black-candle chandelier."""
import sand3d as s3d

STEEL = ("steel", "#1e2226")
CERAMIC = ("ceramic", "#181a1e")
FLAME = ("light", "#ff9f1c")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chandelier_base", 180, 24), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chandelier_stem", 48, 220), *STEEL), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chandelier_hub", 120, 48), *STEEL), z=244))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chandelier_chain", 18, 208), *STEEL), z=292))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"bat_arm_{i}", 220, 24, 24), *STEEL), x=150, z=250, rz=i * 60))
            parts.append(s3d.at(s3d.material(s3d.box(f"bat_wing_{i}", 120, 18, 70), *STEEL), x=260, z=250, rz=i * 60))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"black_candle_{i}", 34, 90), *CERAMIC), x=220, z=274))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 24, 48, d2=4), *FLAME), x=220, z=364))
    return s3d.assembly("hallow_vampire_bat_chandelier", *parts)
