"""Improvised desert corrugated salvage shack with 3 old tires holding down the tin roof (2250x1950x2320 mm)."""
import sand3d as s3d

RUST = ("steel", "#704228")
GALV = ("brushed_steel", "#8E949A")
TIRE = ("rubber", "#222426")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("wl", 30, 1780, 1980), *RUST), x=-1020, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wr", 30, 1780, 1980), *GALV), x=1020, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wb", 2060, 30, 1920), *RUST), y=880, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("roof", 2240, 2020, 28), *GALV), z=2010, rx=-5))
    # Three scrap tires resting on roof to stop desert wind uplift
    with s3d.facets(18):
        for tx, ty in ((-620, -280), (40, 160), (640, -180)):
            parts.append(s3d.at(s3d.material(s3d.tube(f"roof_tire_{tx}", 560, 310, 175), *TIRE), x=tx, y=ty, z=2035, rx=-5))
    asm = s3d.assembly("corrugated_shack_tire_weighted", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
