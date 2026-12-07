"""Welded steel chevaux-de-frise anti-rush barricade with iron spikes 1960x1120x1280 mm."""
import sand3d as s3d

STEEL = ("steel", "#42484E")
RUST = ("painted_metal", "#82442C")
TIP = ("brushed_steel", "#7E868E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_skid_f", 1960, 120, 48), *STEEL), y=-340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ground_skid_b", 1960, 120, 48), *STEEL), y=340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("spine_beam", 1960, 160, 160), *STEEL), z=420))
    with s3d.facets(8):
        for sx in range(-760, 840, 340):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spike_a_{sx}", 110, 1140), *STEEL), x=sx, y=-340, z=36, rx=-34))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spike_b_{sx}", 110, 1140), *STEEL), x=sx, y=340, z=36, rx=34))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tip_a_{sx}", 110, 260, d2=16), *TIP), x=sx, y=280, z=980, rx=-34))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tip_b_{sx}", 110, 260, d2=16), *TIP), x=sx, y=-280, z=980, rx=34))
    return s3d.assembly("barricade_metal_frise", *parts)
