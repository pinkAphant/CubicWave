"""Vertical nuclear fuel-rod transfer cask with radial fins and trunnion lid."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
FIN = ("brushed_steel", "#8C9298")
DARK = ("painted_metal", "#26282C")

WIDTH = 780
HEIGHT = 1650


def build():
    parts = []
    with s3d.facets(18):
        skirt = s3d.at(s3d.material(s3d.cylinder("forklift_base_skirt", 780, 120), *DARK), z=0)
        body = s3d.at(s3d.material(s3d.cylinder("cask_body", 620, 1320), *STEEL), z=120)
        lid = s3d.at(s3d.material(s3d.cylinder("trunnion_lid", 680, 110), *FIN), z=1440)
        parts.extend([skirt, body, lid])

        for i in range(8):
            fin = s3d.at(
                s3d.material(s3d.box(f"heat_fin_{i}", 120, 24, 1180), *FIN),
                x=0,
                y=340,
                z=180,
                rz=i * 45,
            )
            parts.append(fin)

    for i, (tx, ty) in enumerate([(-220, 0), (220, 0)]):
        trunnion = s3d.at(
            s3d.material(s3d.box(f"trunnion_boss_{i}", 80, 120, 120), *DARK),
            x=tx,
            y=ty,
            z=1420,
        )
        parts.append(trunnion)

    return s3d.assembly("fusion_fuel_rod_cask", *parts)
