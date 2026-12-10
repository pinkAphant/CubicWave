"""Rooftop industrial concrete_tar water tower seated at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#a8b0b6")
STEEL = ("steel", "#383D42")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 110, 110, 1400), *STEEL), x=sx * 520, y=sy * 520, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_body", 1400, 820), *TAR), z=1400))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cap", 1520, 180, d2=120), *GALV), z=2220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("riser_pipe", 140, 1400), *GALV), z=0))
    return s3d.assembly("roof_tar_water_tower", *parts)
